from users.views.decorator import StaffEnableDisableDecorator, AdminEnableDisableDecorator
from core.permissions import SuperAdminAPIView, AdminAPIView
from users.models import Users


class AdminRecoverView(SuperAdminAPIView):
    @AdminEnableDisableDecorator()
    def delete(self, request, user_id):
        user = Users.admin.get(id=user_id)
        return {
            "modified_by" :request.user.id ,
            "is_deleted": False}



class StaffRecoverView(AdminAPIView):
    @StaffEnableDisableDecorator()
    def delete(self, request, user_id):
        user = Users.staff.get(id=user_id)
        return {
            "modified_by" :request.user.id ,
            "is_deleted": False}
    