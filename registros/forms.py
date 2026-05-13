from django import forms
from django.contrib.auth.models import User
from .models import Deposito, Pago, Venta


class RegistroUsuarioForm(forms.ModelForm):
    password1 = forms.CharField(
        label='Contraseña',
        widget=forms.PasswordInput
    )

    password2 = forms.CharField(
        label='Confirmar contraseña',
        widget=forms.PasswordInput
    )

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name']

        labels = {
            'username': 'Usuario',
            'first_name': 'Nombres',
            'last_name': 'Apellidos',
        }

    def clean_username(self):
        username = self.cleaned_data.get('username')

        if User.objects.filter(username=username).exists():
            raise forms.ValidationError('Este usuario ya existe. Usa otro nombre de usuario.')

        return username

    def clean(self):
        cleaned_data = super().clean()

        password1 = cleaned_data.get('password1')
        password2 = cleaned_data.get('password2')

        if password1 and password2 and password1 != password2:
            raise forms.ValidationError('Las contraseñas no coinciden.')

        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        user.is_active = False

        if commit:
            user.save()

        return user


class DepositoForm(forms.ModelForm):
    class Meta:
        model = Deposito
        exclude = ['usuario_promotor']

        widgets = {
            'fecha_abono': forms.DateInput(attrs={'type': 'date'}),
            'observacion_cajero': forms.Textarea(attrs={'rows': 3}),
        }


class PagoForm(forms.ModelForm):
    class Meta:
        model = Pago
        exclude = ['usuario_promotor']

        widgets = {
            'fecha_abono': forms.DateInput(attrs={'type': 'date'}),
            'observacion_cajero': forms.Textarea(attrs={'rows': 3}),
        }


class VentaForm(forms.ModelForm):
    class Meta:
        model = Venta
        exclude = ['usuario_promotor']

    def clean(self):
        cleaned_data = super().clean()

        proveedor = cleaned_data.get('proveedor')
        imagen = cleaned_data.get('imagen')

        if proveedor == 'BC' and not imagen:
            raise forms.ValidationError('Cuando el proveedor es BC, es obligatorio subir una imagen.')

        return cleaned_data