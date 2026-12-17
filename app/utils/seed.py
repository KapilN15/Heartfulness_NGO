
from app import db
from app.models import User


def seed_data():
    """Create default users only when they do not already exist."""

    default_users = [
        ("sa1", "passsa1", "super_admin"),
        ("sa2", "passsa2", "super_admin"),
        ("sa3", "passsa3", "super_admin"),

        ("ad1", "passad1", "admin"),
        ("ad2", "passad2", "admin"),

        ("co1", "passco1", "coordinator"),
        ("co2", "passco2", "coordinator"),

        ("tr1", "passtr1", "trainer"),
        ("tr2", "passtr2", "trainer"),
        ("tr3", "passtr3", "trainer"),
        ("tr4", "passtr4", "trainer"),
        ("tr5", "passtr5", "trainer"),
    ]

    for username, password, role in default_users:

        existing_user = User.query.filter_by(
            username=username
        ).first()

        if existing_user is None:
            user = User(
                username=username,
                role=role,
                full_name=username.upper(),
                status="active"
            )

            user.set_password(password)

            db.session.add(user)

    db.session.commit()

    print("Default users seeded successfully.")
