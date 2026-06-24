import time
import logging

logger = logging.getLogger(__name__)

class TiempoEjecucionMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # LIFO: Operaciones previas a la vista (Request)
        inicio = time.time()
        print(f"-> [MIDDLEWARE] Interceptando Request para: {request.path}")

        # Pasar control a la siguiente capa o vista
        response = self.get_response(request)

        # LIFO: Operaciones posteriores a la vista (Response)
        tiempo_total = time.time() - inicio
        print(f"<- [MIDDLEWARE] Retornando Response de: {request.path} | Tiempo: {tiempo_total:.4f} segundos")

        return response
