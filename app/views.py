from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.request import Request
from rest_framework.exceptions import NotFound

from .models import Model, Car
from .serializers import CarSerializer

class CarsView(APIView):
    def get(self, request: Request, pk=None):
        if pk:
            car = Car.objects.filter(pk=pk).first()  
            
            if not car:
                raise NotFound("Bunday mashina topilmadi")
            
            serializer = CarSerializer(car)
            return Response(serializer.data)
        
        cars = Car.objects.all()
        serializer = CarSerializer(cars, many=True)
        return Response(serializer.data)
    
    def post(self, request: Request):
        serializer = CarSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "message": "Mashina muafaqqiyatli saqlandi",
                "data": serializer.data
            }, status=201)
        return Response(serializer.errors, status=400)
        
    def put(self, request, pk=None):
        if not pk:
            raise NotFound({"message": "Foydalanuvchhi ID raqami kiritilmadi"})
            
        car = Car.objects.filter(pk=pk).first()
        if not car:
            raise NotFound({"message": "Bunday mashina topilmadi"})
            
        serializer = CarSerializer(car, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "message": "Malumotlar yangilandi. ",
                "data": serializer.data
            })
        return Response(serializer.errors, status=400)
    
    def delete(self, request, pk=None):
        if not pk:
            raise NotFound({"message": "Foydalanuvchhi ID raqami kiritilmadi"})
            
        car = Car.objects.filter(pk=pk).first()
        if not car:
            raise NotFound({"message": "Bunday mashina topilmadi"})
        
        car.delete()
        
        return Response({"message": "Car o'chirildi. "}, status=204)
