from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from django.contrib.auth.hashers import make_password, check_password
from .models import User
from .serializers import UserSerializer, LoginSerializer


@api_view(["POST"])
def create_user(request):
    data = request.data.copy()
    # Hash password before saving
    if 'password' in data:
        data['password'] = make_password(data['password'])

    serializer = UserSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        return Response(
            {"message": "User created successfully", "data": serializer.data},
            status=status.HTTP_201_CREATED
        )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["POST"])
def login_user(request):
    serializer = LoginSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    print(serializer.validated_data)

    email = serializer.validated_data['email']
    password = serializer.validated_data['password']

    try:
        user = User.objects.get(email=email)
    except User.DoesNotExist:
        return Response({"error": "Invalid email"}, status=status.HTTP_401_UNAUTHORIZED)
    # ✅ Directly check password, no rehash
    if not check_password(password, user.password):
        return Response({"error": "Invalid password"}, status=status.HTTP_401_UNAUTHORIZED)

    return Response({
        "message": "Login successful",
        "id": user.id,
        "email": user.email
    }, status=status.HTTP_200_OK)