from django import forms


class ContactForm(forms.Form):
    name = forms.CharField(
        max_length=120,
        label='Full Name',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your full name'}),
    )
    email = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'you@example.com'}),
    )
    phone = forms.CharField(
        max_length=30,
        required=False,
        label='Phone',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+254 ...'}),
    )
    subject = forms.CharField(
        max_length=150,
        initial='Request a Quote',
        label='Subject',
        widget=forms.TextInput(attrs={'class': 'form-control'}),
    )
    message = forms.CharField(
        label='Message',
        widget=forms.Textarea(attrs={'rows': 6, 'class': 'form-control', 'placeholder': 'Tell us about your needs...'}),
    )

    def clean_message(self):
        message = self.cleaned_data['message']
        if len(message.strip()) < 10:
            raise forms.ValidationError('Please provide a bit more detail so we can assist you effectively.')
        return message
