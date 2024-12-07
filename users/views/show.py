from users.views.decorator import AdminEnableDisableDecorator, StaffEnableDisableDecorator
from core.permissions import AdminAPIView, SuperAdminAPIView
from users.models import Users


class StaffShowView(AdminAPIView):
    @StaffEnableDisableDecorator()
    def patch(self, request, user_id):
        return {
            "modified_by" :request.user.id ,
            "is_hidden": False
        }
    

class AdminShowView(SuperAdminAPIView):
    @AdminEnableDisableDecorator()
    def patch(self, request, user_id):
        return {
            "modified_by" :request.user.id ,
            "is_g¥hidden": False
        }