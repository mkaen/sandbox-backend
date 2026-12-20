
from src.features.users.schemas import UserUpdatedDataRequestSchema
from src.constants import UserRoles
from src.db.models import User



def create_deactivated_email(id, email):
    return f"deleted_{id}_{email}"


def handle_role_change_permission(role: UserRoles, current_user: User, user: User) -> bool:
    return user.role != role and current_user.role == UserRoles.ADMIN


def has_password_change_required(data: UserUpdatedDataRequestSchema) -> bool:
    """Check that data includes old and new password values."""
    return data and data.old_password and data.new_password
