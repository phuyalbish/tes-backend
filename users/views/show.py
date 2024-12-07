from users.views.decorator import EnableDisableDecorator
from core.permissions import AdminAPIView, SuperAdminAPIView
from users.models import Users


class StaffShowView(AdminAPIView):
    @EnableDisableDecorator()
    def delete(self, request, user_id):
        user = Users.objects.get(id=user_id)
        return {
            "modified_by" :request.user.id ,
            "is_hidden": False
        }
    

class AdminShowView(SuperAdminAPIView):
    @EnableDisableDecorator()
    def delete(self, request, user_id):
        user = Users.objects.get(id=user_id)
        return {
            "modified_by" :request.user.id ,
            "is_g¥hidden": False
        }