"""
Database models for the blog application.
"""

from datetime import datetime
from typing import List, Optional

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Table,
    Text,
    CheckConstraint,
)
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship

Base = declarative_base()


# Association table for many-to-many relationship between posts and categories
post_categories = Table(
    "post_categories",
    Base.metadata,
    Column("post_id", Integer, ForeignKey("posts.id"), primary_key=True),
    Column("category_id", Integer, ForeignKey("categories.id"), primary_key=True),
    Column("created_at", DateTime(timezone=True), default=datetime.utcnow),
)


class User(Base):
    """User model for blog authors and subscribers."""

    __tablename__ = "users"

    id: int = Column(Integer, primary_key=True, index=True)
    username: str = Column(String(50), unique=True, nullable=False, index=True)
    email: str = Column(String(255), unique=True, nullable=False, index=True)
    password_hash: str = Column(String(255), nullable=False)
    first_name: Optional[str] = Column(String(100))
    last_name: Optional[str] = Column(String(100))
    bio: Optional[str] = Column(Text)
    avatar_url: Optional[str] = Column(String(500))
    is_active: bool = Column(Boolean, default=True)
    created_at: datetime = Column(DateTime(timezone=True), default=datetime.utcnow)
    updated_at: datetime = Column(
        DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow
    )

    # Relationships
    posts: List["Post"] = relationship("Post", back_populates="author")
    comments: List["Comment"] = relationship("Comment", back_populates="author")
    favorites: List["UserFavorite"] = relationship("UserFavorite", back_populates="user")
    subscriptions: List["Subscription"] = relationship(
        "Subscription",
        foreign_keys="[Subscription.subscriber_id]",
        back_populates="subscriber",
    )
    subscribers: List["Subscription"] = relationship(
        "Subscription",
        foreign_keys="[Subscription.target_user_id]",
        back_populates="target_user",
    )

    def __repr__(self) -> str:
        return f"<User(id={self.id}, username='{self.username}')>"


class Category(Base):
    """Category model for post tags and categorization."""

    __tablename__ = "categories"

    id: int = Column(Integer, primary_key=True, index=True)
    name: str = Column(String(100), unique=True, nullable=False, index=True)
    description: Optional[str] = Column(Text)
    color: str = Column(String(7), default="#000000")
    created_at: datetime = Column(DateTime(timezone=True), default=datetime.utcnow)

    # Relationships
    posts: List["Post"] = relationship(
        "Post", secondary=post_categories, back_populates="categories"
    )

    def __repr__(self) -> str:
        return f"<Category(id={self.id}, name='{self.name}')>"


class Post(Base):
    """Post model for blog articles."""

    __tablename__ = "posts"

    id: int = Column(Integer, primary_key=True, index=True)
    title: str = Column(String(255), nullable=False)
    content: str = Column(Text, nullable=False)
    excerpt: Optional[str] = Column(Text)
    slug: str = Column(String(300), unique=True, nullable=False, index=True)
    author_id: int = Column(Integer, ForeignKey("users.id"), nullable=False)
    status: str = Column(String(20), default="draft")
    featured_image_url: Optional[str] = Column(String(500))
    read_time_minutes: int = Column(Integer, default=0)
    created_at: datetime = Column(DateTime(timezone=True), default=datetime.utcnow)
    updated_at: datetime = Column(
        DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow
    )
    published_at: Optional[datetime] = Column(DateTime(timezone=True))

    # Relationships
    author: User = relationship("User", back_populates="posts")
    categories: List[Category] = relationship(
        "Category", secondary=post_categories, back_populates="posts"
    )
    comments: List["Comment"] = relationship("Comment", back_populates="post")
    favorites: List["UserFavorite"] = relationship("UserFavorite", back_populates="post")

    __table_args__ = (
        CheckConstraint(
            status.in_(["draft", "published", "archived"]), name="check_post_status"
        ),
    )

    def __repr__(self) -> str:
        return f"<Post(id={self.id}, title='{self.title}')>"


class UserFavorite(Base):
    """User favorites model for saving posts."""

    __tablename__ = "user_favorites"

    id: int = Column(Integer, primary_key=True, index=True)
    user_id: int = Column(Integer, ForeignKey("users.id"), nullable=False)
    post_id: int = Column(Integer, ForeignKey("posts.id"), nullable=False)
    created_at: datetime = Column(DateTime(timezone=True), default=datetime.utcnow)

    # Relationships
    user: User = relationship("User", back_populates="favorites")
    post: Post = relationship("Post", back_populates="favorites")

    def __repr__(self) -> str:
        return f"<UserFavorite(user_id={self.user_id}, post_id={self.post_id})>"


class Comment(Base):
    """Comment model for post comments with threading support."""

    __tablename__ = "comments"

    id: int = Column(Integer, primary_key=True, index=True)
    content: str = Column(Text, nullable=False)
    author_id: int = Column(Integer, ForeignKey("users.id"), nullable=False)
    post_id: int = Column(Integer, ForeignKey("posts.id"), nullable=False)
    parent_comment_id: Optional[int] = Column(Integer, ForeignKey("comments.id"))
    is_edited: bool = Column(Boolean, default=False)
    created_at: datetime = Column(DateTime(timezone=True), default=datetime.utcnow)
    updated_at: datetime = Column(
        DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow
    )

    # Relationships
    author: User = relationship("User", back_populates="comments")
    post: Post = relationship("Post", back_populates="comments")
    parent_comment: Optional["Comment"] = relationship(
        "Comment", remote_side=[id], backref="replies"
    )

    def __repr__(self) -> str:
        return f"<Comment(id={self.id}, author_id={self.author_id})>"


class Subscription(Base):
    """Subscription model for user following system."""

    __tablename__ = "subscriptions"

    id: int = Column(Integer, primary_key=True, index=True)
    subscriber_id: int = Column(Integer, ForeignKey("users.id"), nullable=False)
    target_user_id: int = Column(Integer, ForeignKey("users.id"), nullable=False)
    created_at: datetime = Column(DateTime(timezone=True), default=datetime.utcnow)

    # Relationships
    subscriber: User = relationship(
        "User", foreign_keys=[subscriber_id], back_populates="subscriptions"
    )
    target_user: User = relationship(
        "User", foreign_keys=[target_user_id], back_populates="subscribers"
    )

    __table_args__ = (
        CheckConstraint(
            "subscriber_id != target_user_id", name="check_no_self_subscription"
        ),
    )

    def __repr__(self) -> str:
        return f"<Subscription(subscriber={self.subscriber_id}, target={self.target_user_id})>"