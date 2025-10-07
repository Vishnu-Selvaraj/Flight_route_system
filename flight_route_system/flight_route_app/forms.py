from django import forms
from .models import Routes

class RouteForm(forms.ModelForm):
    #Overriding the departure and designation dropdowns with charfield
    departure = forms.CharField(max_length=10, label="Departure Code")
    destination = forms.CharField(max_length=10, label="Destination Code")
    duration = forms.DecimalField(
        min_value=1,
        max_digits=10,
        decimal_places=1,
        widget=forms.NumberInput(attrs={'placeholder': 'Enter Duration in km'})
    )
    class Meta:
        model = Routes
        fields = ['departure','destination','position','duration']
        
        
class SearchForm(forms.ModelForm):
    class Meta:
        model = Routes
        fields = ['departure','position']