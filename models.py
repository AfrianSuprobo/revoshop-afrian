from extensions import db # Import the database extension for defining models and relationships

# Association table for many-to-many relationship between orders and products
order_items = db.Table(
    "order_items",
    db.Column(
        "order_id",
        db.Integer,
        db.ForeignKey("orders.id", onupdate="CASCADE", ondelete="CASCADE"),
        primary_key=True,
    ),
    db.Column(
        "product_id",
        db.Integer,
        db.ForeignKey("products.id", onupdate="CASCADE", ondelete="RESTRICT"),
        primary_key=True,
    ),
)

# User model representing the users of the application
class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(
        db.DateTime(timezone=True),
        server_default=db.func.now(),
        nullable=False,
    )
    role = db.Column(
        db.String(20),
        nullable=False,
        server_default="customer",
        default="customer",
    )

    # One-to-many: a user can have many orders
    orders = db.relationship("Order", back_populates="user", lazy=True)

    def to_dict(self):
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "role": self.role,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }


# Category model representing product categories
class Category(db.Model):
    __tablename__ = "categories"

    id = db.Column(db.Integer, primary_key=True)
    category_name = db.Column(db.String(100), unique=True, nullable=False)
    created_at = db.Column(
        db.DateTime(timezone=True),
        server_default=db.func.now(),
        nullable=False,
    )

    # One-to-many: a category can have many products
    products = db.relationship("Product", back_populates="category", lazy=True)


# Order model representing customer orders
class Order(db.Model):
    __tablename__ = "orders"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id", onupdate="CASCADE", ondelete="RESTRICT"),
        nullable=False,
    )
    order_date = db.Column(
        db.DateTime(timezone=True),
        server_default=db.func.now(),
        nullable=False,
    )
    status = db.Column(
        db.String(30),
        nullable=False,
        server_default="pending",
    )
    total_amount = db.Column(
        db.Numeric(10, 2),
        nullable=False,
    )

    user = db.relationship("User", back_populates="orders")
    products = db.relationship(
        "Product",
        secondary=order_items,
        back_populates="orders",
    )


# Product model representing products available for purchase
class Product(db.Model):
    __tablename__ = "products"

    id = db.Column(db.Integer, primary_key=True)
    category_id = db.Column(
        db.Integer,
        db.ForeignKey("categories.id", onupdate="CASCADE", ondelete="RESTRICT"),
        nullable=False,
    )
    product_name = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=True)
    price = db.Column(db.Numeric(10, 2), nullable=False)
    stock_quantity = db.Column(db.Integer, nullable=False)
    created_at = db.Column(
        db.DateTime(timezone=True),
        server_default=db.func.now(),
        nullable=False,
    )

    # Many-to-one: a product belongs to a category
    category = db.relationship("Category", back_populates="products")

    # Many-to-many: a product can be part of many orders
    orders = db.relationship(
        "Order",
        secondary=order_items,
        back_populates="products",
    )
    