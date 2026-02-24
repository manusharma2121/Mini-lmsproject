from django.urls import path
from .views import CourseListCreateView, AssignmentListCreateView, SubmissionListCreateView, EnrollCourseView

urlpatterns = [
    path('', CourseListCreateView.as_view(), name='course-list-create'),
    path('assignments/', AssignmentListCreateView.as_view(), name='assignment-list-create'),
    path('submissions/', SubmissionListCreateView.as_view(), name='submission-list-create'),
    path('<int:pk>/enroll/', EnrollCourseView.as_view(), name='enroll-course'),
]