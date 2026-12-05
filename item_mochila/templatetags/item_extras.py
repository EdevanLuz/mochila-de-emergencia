from django import template
from django.utils import timezone

register = template.Library()


@register.filter(name='expiration_status')
def expiration_status(value):
    """Retorna o status de validade do item."""
    if not value:
        return 'no_date'
    
    try:
        # Garante que funciona tanto com datetime quanto com date
        exp_date = value.date() if hasattr(value, 'date') else value
        today = timezone.now().date()
        delta = (exp_date - today).days
        
        if delta < 0:
            return 'expired'      # Vencido
        elif delta <= 7:
            return 'warning'     # Próximo do vencimento (até 7 dias)
        else:
            return 'valid'       # Dentro da validade
    except Exception:
        return 'invalid'
