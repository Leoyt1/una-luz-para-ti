
from django.shortcuts import render
from django.http import JsonResponse
from django.utils import timezone

from .sorpresas import SORPRESAS


def obtener_dia_actual():
    hoy = timezone.localdate()

    if hoy.year == 2026 and hoy.month == 12:
        return 2  # SOLO PARA PRUEBAS LOCALES

    return 0


def inicio(request):
    return render(request, 'principal/inicio.html')


def calendario(request):
    return render(request, 'principal/calendario.html', {
        'dia_actual': obtener_dia_actual(),
    })


def detalle_sorpresa(request, dia):
    dia_actual = obtener_dia_actual()

    # Comprobar que el día sea válido
    if dia < 1 or dia > 25:
        return JsonResponse(
            {'error': 'Día no válido.'},
            status=404
        )

    # Comprobar que la sorpresa esté desbloqueada
    if dia > dia_actual:
        return JsonResponse(
            {'error': 'Esta sorpresa todavía está bloqueada.'},
            status=403
        )

    sorpresa = SORPRESAS.get(dia)

    if sorpresa is None:
        return JsonResponse(
            {'error': 'Esta sorpresa todavía no está preparada.'},
            status=404
        )

    return JsonResponse(sorpresa)
