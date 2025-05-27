from core.permissions import AdminAPIView, SuperAdminAPIView
from users.views.decorator import (AdminEnableDisableDecorator,
                                   StaffEnableDisableDecorator)


class AdminDeleteView(SuperAdminAPIView):
    @AdminEnableDisableDecorator()
    def delete(self, request, user_id):
        return { "is_deleted": True}


class StaffDeleteView(AdminAPIView):
    @StaffEnableDisableDecorator()
    def delete(self, request, user_id):
        return {"is_deleted": True}
