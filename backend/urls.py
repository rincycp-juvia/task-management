from rest_framework.routers import DefaultRouter
from task.views import TaskViewset

router = DefaultRouter()
router.register('task',TaskViewset)

urlpatterns = router.urls
