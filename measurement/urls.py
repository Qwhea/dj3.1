from django.urls import path

from measurement.views import SensorList, SensorDetail, MeasurementCreate

urlpatterns = [
    # TODO: зарегистрируйте необходимые маршруты
    path('sensors/', SensorList.as_view()),
    path('sensors/<pk>/', SensorDetail.as_view()),
    path('measurements/', MeasurementCreate.as_view()),

]
