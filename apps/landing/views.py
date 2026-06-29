from django.shortcuts import render

def landing_index(request):
    """
    Renders the public landing index or welcome experience.
    """
    return render(request, 'landing/index.html', {'is_landing': True})


