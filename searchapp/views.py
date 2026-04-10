

# from rest_framework.viewsets import ModelViewSet
# from django.db.models import Q
# from .models import Product
# from .serializers import ProductSerializer


# class ProductViewSet(ModelViewSet):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer

#     def get_queryset(self):
#         query = self.request.GET.get('q', '').strip()

#         if query:
#             return Product.objects.filter(
#                 Q(name__icontains=query) |
#                 Q(description__icontains=query)
#             )

#         return Product.objects.all()





# from rest_framework.viewsets import ModelViewSet
# from django.db.models import Q
# from .models import Product
# from .serializers import ProductSerializer


# class ProductViewSet(ModelViewSet):
#     serializer_class = ProductSerializer

#     def get_queryset(self):
#         query = self.request.GET.get('q', '').strip()
#         category = self.request.GET.get('category', '').strip()

#         queryset = Product.objects.all()

#         # 🔍 Search in name, description, AND category
#         if query:
#             queryset = queryset.filter(
#                 Q(name__icontains=query) |
#                 Q(description__icontains=query) |
#                 Q(category__name__icontains=query)   # ✅ added
#             )

#         # 📂 Filter by category dropdown
#         if category:
#             queryset = queryset.filter(
#                 category__name__icontains=category
#             )

#         return queryset




from rest_framework.viewsets import ModelViewSet
from django.db.models import Q
from .models import Product,Category
from .serializers import ProductSerializer,CategorySerializer


class ProductViewSet(ModelViewSet):
    serializer_class = ProductSerializer

    def get_queryset(self):
        query = self.request.GET.get('q', '').strip()
        category = self.request.GET.get('category', '').strip()

        queryset = Product.objects.all()

        # 🔍 Search (name + description + category)
        if query:
            queryset = queryset.filter(
                Q(name__icontains=query) |
                Q(description__icontains=query) |
                Q(category__name__icontains=query)
            )

        # 📂 Category filter (EXACT match better)
        if category:
            queryset = queryset.filter(
                category__name__iexact=category   # ✅ better than icontains
            )

        return queryset



class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer