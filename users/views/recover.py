from users.views.decorator import EnableDisableDecorator
from core.permissions import SuperAdminAPIView, AdminAPIView
from users.models import Users


class AdminRecoverView(SuperAdminAPIView):
    @EnableDisableDecorator()
    def delete(self, request, user_id):
        user = Users.objects.get(id=user_id)
        return {
            "modified_by" :request.user.id ,
            "is_deleted": False}



class StaffRecoverView(AdminAPIView):
    @EnableDisableDecorator()
    def delete(self, request, user_id):
        user = Users.objects.get(id=user_id)
        return {
            "modified_by" :request.user.id ,
            "is_deleted": False}
    