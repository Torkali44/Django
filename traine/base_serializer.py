import json

class BaseSerializer:
    def __init__(self, instance=None, data=None, many=False):
        self.instance = instance
        self.data_input = data
        self.many = many

    def to_representation(self, obj):
        """Converts model instance to dictionary"""
        data = {}
        for field in obj._meta.fields:
            # Basic type conversion for JSON
            try:
                value = getattr(obj, field.name)
                if hasattr(value, 'pk'): # ForeignKey
                    data[field.name] = value.pk
                elif hasattr(value, 'url'): # File/ImageField
                    data[field.name] = value.url if value and hasattr(value, 'name') and value.name else None
                else:
                    data[field.name] = str(value) if value is not None else None
            except (ValueError, AttributeError):
                data[field.name] = None
        return data

    @property
    def data(self):
        if self.many:
            return [self.to_representation(obj) for obj in self.instance]
        return self.to_representation(self.instance)

    def is_valid(self):
        # Very basic validation: just check if data_input exists
        return self.data_input is not None

    def save(self):
        if self.instance:
            # Update
            for key, value in self.data_input.items():
                setattr(self.instance, key, value)
            self.instance.save()
            return self.instance
        else:
            # Create (needs model class, usually passed in Meta)
            model = self.Meta.model
            obj = model.objects.create(**self.data_input)
            return obj

    class Meta:
        model = None
