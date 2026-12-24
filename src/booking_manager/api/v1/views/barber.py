from ..serializers import BarberSerializer
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from account.models import Barber
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from django.http import Http404



class BarberViewList(ListCreateAPIView):
    queryset = Barber.objects.select_related('barbershop', 'user').all()
    serializer_class = BarberSerializer

class  BarberDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Barber.objects.select_related('barbershop', 'user').all()
    serializer_class = BarberSerializer
















# class BarberViewList(APIView):
#     def get(self, request, format=None):
#         instance = Barber.objects.select_related('barbershop', 'user').all()
#         serializer = BarberSerializer(instance, many=True)
#         return Response(serializer.data)
#
#     def post(self, request, format=None):
#         serializer = BarberSerializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)
#
#
# class BarberDetailView(APIView):
#     def get_object(self, pk):
#         try:
#             return Barber.objects.get(pk=pk)
#         except Barber.DoesNotExist:
#             raise Http404
#
#     def get(self, request, pk, format=None):
#         instance = self.get_object(pk)
#         serializer = BarberSerializer(instance)
#         return Response(serializer.data)
#
#     def put(self, request, pk, format=None):
#         instance = self.get_object(pk)
#         serializer = BarberSerializer(instance, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#     def delete(self, request, pk, format=None):
#         instance = self.get_object(pk)
#         instance.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)