from users.views.decorator import StaffEnableDisableDecorator, AdminEnableDisableDecorator
from core.permissions import AdminAPIView, SuperAdminAPIView
from users.models import Users


class StaffHideView(AdminAPIView):
    @StaffEnableDisableDecorator()
    def patch(self, request, user_id):
        return {
            "modified_by" :request.user.id,
            "is_hidden": True
        }
    
class AdminHideView(SuperAdminAPIView):
    @AdminEnableDisableDecorator()
    def patch(self, request, user_id):
        return {
            "modified_by" :request.user.id ,
            "is_hidden": True
        }