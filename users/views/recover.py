from core.permissions import AdminAPIView, SuperAdminAPIView
from users.models import Users
from users.views.decorator import (AdminEnableDisableDecorator,
                                   StaffEnableDisableDecorator)


class AdminRecoverView(SuperAdminAPIView):
    @AdminEnableDisableDecorator()
    def delete(self, request, user_id):
        user = Users.admin.get(id=user_id)
        return {"modified_by": request.user.id, "is_deleted": False}


class StaffRecoverView(AdminAPIView):
    @StaffEnableDisableDecorator()
    def delete(self, request, user_id):
        user = Users.staff.get(id=user_id)
        return {"modified_by": request.user.id, "is_deleted": False}
