# to create a custom login view that returns the token and user ID.
from rest_framework.viewsets import ModelViewSet
from rest_framework.authtoken.views import ObtainAuthToken
# to create a custom response for our login view.
from rest_framework.response import Response
# to access the Token model and retrieve the token for the authenticated user.
from rest_framework.authtoken.models import Token
# to create a viewset for our Asset model, which provides CRUD operations out of the box.
from rest_framework import viewsets
# to import the Asset model, which we will use in our AssetViewSet to define the queryset and serializer.
from .models import Asset
# to import the AssetSerializer, which we will use in our AssetViewSet to serialize and deserialize Asset instances.
from .serializers import AssetSerializer
from .permissions import IsAdminOrReadOnly
from rest_framework.permissions import IsAuthenticated, IsAdminUser


# to create a custom login view that inherits from ObtainAuthToken, which provides the logic for authenticating users and generating tokens.
class LoginView(ObtainAuthToken):

    # to override the post method of ObtainAuthToken, which is called when a POST request is made to the login endpoint. This allows us to customize the response that is returned after a successful login.
    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)
        token = Token.objects.get(key=response.data['token'])

        return Response({
            "token": token.key,
            "user_id": token.user_id
        })

#   
class AssetViewSet(ModelViewSet):
    queryset = Asset.objects.all()
    serializer_class = AssetSerializer
    permission_classes = [IsAdminOrReadOnly]
