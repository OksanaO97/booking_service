from rest_framework.decorators import api_view, renderer_classes, parser_classes
from rest_framework.response import Response
from rest_framework.renderers import JSONRenderer
from booking_manager.models import Booking, BookingService, Product, Comment, Barbershop, ProductBooking
from .serializers import BarberSerializer, ClientSerializer, BookingSerializer, BookingServiceSerializer, ProductSerializer, CommentSerializer
from rest_framework.parsers import JSONParser, FormParser
from rest_framework.views import APIView
from account.models import Barber, Client
from rest_framework import status
from django.http import Http404
from rest_framework.generics import ListAPIView
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from .permissions import CommentPermission
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import BaseAuthentication
import time
from django.core.cache import caches






@api_view(['GET', 'POST'])
def hello_world(request):
    if request.method == 'POST':
        return Response({"message": "Got some data!"})
    return Response({"message": "Hello, world!"})




class BarberViewList(APIView):
    def get(self, request, format=None):
        instance = Barber.objects.all()
        serializer = BarberSerializer(instance, many=True)
        return Response(serializer.data)

    def post(self, request, format=None):
        serializer = BarberSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class BarberDetailView(APIView):
    def get_object(self, pk):
        try:
            return Barber.objects.get(pk=pk)
        except Barber.DoesNotExist:
            raise Http404

    def get(self, request, pk, format=None):
        instance = self.get_object(pk)
        serializer = BarberSerializer(instance)
        return Response(serializer.data)

    def put(self, request, pk, format=None):
        instance = self.get_object(pk)
        serializer = BarberSerializer(instance, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk, format=None):
        instance = self.get_object(pk)
        instance.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)





class ClientViewList(APIView):
    def get(self, request, format=None):
        instance = Client.objects.all()
        serializer = ClientSerializer(instance, many=True)
        return Response(serializer.data)

    def post(self, request, format=None):
        serializer = ClientSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class ClientDetailView(APIView):
    def get_object(self, pk):
        try:
            return Client.objects.get(pk=pk)
        except Client.DoesNotExist:
            raise Http404

    def get(self, request, pk, format=None):
        instance = self.get_object(pk)
        serializer = ClientSerializer(instance)
        return Response(serializer.data)

    def put(self, request,pk,format=None):
        instance=self.get_object(pk)
        serializer = ClientSerializer(instance, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk, format=None):
        instance=self.get_object(pk)
        instance.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)







class BookingViewList(ListCreateAPIView):
    # permission_classes = [IsAuthenticated]
    serializer_class = BookingSerializer

    def get_queryset(self):
        queryset = Booking.objects.all()
        client = self.request.query_params.get('client')
        barber = self.request.query_params.get('barber')
        is_active = self.request.query_params.get('is_active')

        if client:
            queryset = queryset.filter(client_id=client)
        if barber:
            queryset = queryset.filter(barber_id=barber)
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == 'true')

        return queryset

class BookingDetailView(RetrieveUpdateDestroyAPIView):
    # permission_classes = [IsAuthenticated]
    # authentication_classes = [BaseAuthentication]
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer



class BookingServiceViewList(ListCreateAPIView):
    queryset = BookingService.objects.all()
    serializer_class = BookingServiceSerializer

class  BookingServiceDetailView(RetrieveUpdateDestroyAPIView):
    queryset = BookingService.objects.all()
    serializer_class = BookingServiceSerializer


class ProductViewList(ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class  ProductDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer



class CommentViewList(ListCreateAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        client = Client.objects.get(user=self.request.user)
        serializer.save(client=client)


class  CommentDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [CommentPermission]



redis_cache = caches['redis']
class JWTLogoutView(APIView):

    def post(self, request):
        if not request.auth or not hasattr(request.auth, 'get'):
           return Response(
               {"detail": "Действующий JWT-токен не передан."},
                status=status.HTTP_400_BAD_REQUEST,
           )
        jti = request.auth.get('jti')
        exp = request.auth.get('exp')

        remaining_time = max(int(exp - time.time()), 1)

        redis_cache.set(f'blacklist_{jti}', '1', timeout=remaining_time)

        return Response(
            {"detail": "Токен успешно добавлен в Black List в Redis"},
            status=status.HTTP_200_OK,
        )















# @api_view(['GET', 'POST'])
# def hello_world(request):
#     if request.method == 'POST':
#         return Response({"message": "Got some data!"})
#     return Response({"message": "Hello, world!"})



#
# class BookingViewList(APIView):
#     def get(self, request, format=None):
#         instance = Booking.objects.all()
#         serializer = BookingListSerializer(instance, many=True)
#         return Response(serializer.data)
#
#     def post(self, request, format=None):
#         serializer = BookingListSerializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)


# class BookingViewList(ListCreateAPIView):
#     queryset = Booking.objects.all()
#     serializer_class = BookingListSerializer
#
#
#
# class BookingDetailView(RetrieveUpdateDestroyAPIView):
#     queryset = Booking.objects.all()
#     serializer_class = BookingListSerializer


#
# class BookingDetailView(APIView):
#
#
#     def get_object(self, pk):
#         try:
#             return Booking.objects.get(pk=pk)
#         except Booking.DoesNotExist:
#             raise Http404
#
#     def get(self, request, pk, format=None):
#         instance = self.get_object(pk)
#         serializer = BookingListSerializer(instance)
#         return Response(serializer.data)
#
#     def put(self, request, pk, format=None):
#         instance = self.get_object(pk)
#         serializer = BookingListSerializer(instance, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#     def delete(self, request, pk, format=None):
#         instance = self.get_object(pk)
#         instance.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)



















# @api_view(['POST', 'PUT', 'GET'])
# @renderer_classes([JSONRenderer])
# def hello_world(request, pk: int | None = None):
#     if request.method == 'PUT':
#         instance = Booking.objects.get(id=pk)
#         if instance:
#             serializer = BookingSerializer(data=request.data)
#             serializer.update(instance=instance, validated_data=serializer.validated_data)
#     if request.method == 'POST':
#         serializer = BookingSerializer(data=request.data)
#         if serializer.is_valid():
#             instance = serializer.create(request.data)
#             instance.save()
#     if request.method == 'GET' and pk:
#         instance = Booking.objects.get(id=pk)
#         serializer = BookingSerializer(data= {'name':instance.name, "is_active":instance.is_active})
#         serializer.is_valid(raise_exception=True)
#
#         return Response({'name': serializer.validated_data['name'], 'ia_active': serializer.validated_data['is_active']})
#
#
#
#     # if request.method == 'GET':
#     return Response({200:'Ok'})





    # serializer = BookingSerializer(data=request.data)
    # serializer.is_valid()
    # content = {'data':  serializer.validated_data}
    # return Response(content)
    #







# @api_view()
# def hello_world(request):
    # return Response({"message": "Hello, world!"})


#
# @api_view(['GET'])
# @renderer_classes([JSONRenderer])
# def hello_world(request):
#     users = User.objects.all()
#     serializer = UserSerializer(users, many=True)
#     content = {'data':  serializer.data}
#     return Response(content)
