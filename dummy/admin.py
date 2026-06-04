from django.contrib import admin

from dummy.models import Person, Offering, Enrollment, Study, Course, Term

# Register your models here.

admin.site.register(Person)
admin.site.register(Offering)
admin.site.register(Enrollment)
admin.site.register(Study)
admin.site.register(Term)
admin.site.register(Course)