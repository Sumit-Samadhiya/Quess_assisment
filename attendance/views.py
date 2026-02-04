from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Attendance
from .serializers import AttendanceSerializer


class AttendanceView(APIView):
    def get(self, request):
        employee_id = request.query_params.get("employee")

        # 🔥 FIX: employee__id (NOT employee=employee_id)
        if employee_id:
            records = Attendance.objects.filter(employee__id=employee_id)
        else:
            records = Attendance.objects.all()

        serializer = AttendanceSerializer(records, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = AttendanceSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
