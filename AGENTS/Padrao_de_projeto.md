# Padrão de Redirecionamento com HTMX em Views do Django

## Descrição
Este padrão é utilizado nas views baseadas em classes do Django (`CreateView`, `UpdateView`) para integrar o comportamento assíncrono do HTMX. Ao invés de retornar um `HttpResponseRedirect` tradicional, sobrescrevemos o método `form_valid()` para retornar um `HttpResponse` customizado com o cabeçalho `HX-Redirect`.

## Código Exemplo
