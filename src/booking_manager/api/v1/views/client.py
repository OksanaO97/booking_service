from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from ..serializers import  ClientSerializer
from account.models import  Client
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from django.http import Http404



class ClientViewList(ListCreateAPIView):
    queryset = Client.objects.select_related('user').all()
    serializer_class = ClientSerializer

class  ClientDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Client.objects.select_related('user').all()
    serializer_class = ClientSerializer















# class ClientViewList(APIView):
#     def get(self, request, format=None):
#         instance = Client.objects.select_related('user').all()
#         serializer = ClientSerializer(instance, many=True)
#         return Response(serializer.data)
#
#     def post(self, request, format=None):
#         serializer = ClientSerializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)
#
#
# class ClientDetailView(APIView):
#     def get_object(self, pk):
#         try:
#             return Client.objects.get(pk=pk)
#         except Client.DoesNotExist:
#             raise Http404
#
#     def get(self, request, pk, format=None):
#         instance = self.get_object(pk)
#         serializer = ClientSerializer(instance)
#         return Response(serializer.data)
#
#     def put(self, request,pk,format=None):
#         instance=self.get_object(pk)
#         serializer = ClientSerializer(instance, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#     def delete(self, request, pk, format=None):
#         instance=self.get_object(pk)
#         instance.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)
