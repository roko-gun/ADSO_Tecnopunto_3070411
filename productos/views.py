from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from .models import Producto
from .forms import ProductoForm

# crea una vista para listar todos los productos
def lista_productos(request):
   productos_list = Producto.objects.all().order_by('-fecha_ultima_modificacion') # ordenar por fecha de modificacion 
   paginator = Paginator(productos_list, 10) # numerod de productos 10 por pagina 
   page = request.GET.get('page', 1) # Obtienes el numero de pagina 
   try:
       productos = paginator.page(page)
   except (PageNotAnInteger, EmptyPage):
       productos = paginator.page(1)
   return render(request, 'productos/product_list.html', {'productos': productos})

# crea una vista para crear un nuevo producto
def create_product(request):
   form = ProductoForm(request.POST or None) # sies una peticion post, llena el formulario ocon los datos enviados
   if request.method == 'POST' and form.is_valid(): # si el formularios es valido, guarda el nuevo producto 
       form.save()
       return redirect('productos:lista') # reedirige a la lista de productos despues de guardar
   return render(request, 'productos/product_form.html', {'form': form}) # renderiza el formulario vacio para una peticion GET

# Crea una vista para editar un producto existente
def edit_product(request, pk): # pk es la clave primaria del producto a editar
   prod = get_object_or_404(Producto, pk=pk)# obtiene el producto o devuelve un error 404, si no existe 
   form = ProductoForm(request.POST or None, instance=prod) # si es una peticion POST, llena el formulario con los datos enviados
   if request.method == 'POST' and form.is_valid(): # si el formulario es valido, guarda los cambios en el producto
       form.save()
       return redirect('productos:lista')
   return render(request, 'productos/product_form.html', {'form': form})

# crea una vista para eliminar un produto
def delete_product(request, pk):
   prod = get_object_or_404(Producto, pk=pk) # obtiene el producto o devuelve un error 404 si no existe 
   if request.method == 'POST':
       prod.delete()
       return redirect('productos:lista')
   return render(request, 'productos/product_confirm_delete.html', {'producto': prod})


def inicio(request):
   """Vista para la página de inicio de TecnoPunto."""
   context = {
       'tienda': 'TecnoPunto',
       'descripcion': 'Venta de productos tecnológicos',
   }
   return render(request, 'base.html', context)

def inicio(request):
   context = {'tienda': 'TecnoPunto', 'descripcion': 'Venta de productos tecnológicos'}
   return render(request, 'inicio.html', context)



