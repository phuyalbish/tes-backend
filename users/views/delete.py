from users.views.decorator import EnableDisableDecorator
from core.permissions import AdminAPIView, SuperAdminAPIView


class AdminDeleteView(SuperAdminAPIView):
    @EnableDisableDecorator()
    def delete(self, request, user_id):
        return {
            "modified_by" :request.user.id ,
            "is_deleted": True}


class StaffDeleteView(AdminAPIView):
    @EnableDisableDecorator()
    def delete(self, request, user_id):
        return {
            "is_deleted": True,
            "modified_by" :request.user.id 
            
            }


