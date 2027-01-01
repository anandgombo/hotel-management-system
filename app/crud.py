from django import forms
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import path
from django.utils.module_loading import import_string

from . import models as app_models


def _form_class(ent, model):
    if ent.get("form"):
        return import_string(ent["form"])
    meta = type("Meta", (), {"model": model, "fields": ent["fields"]})
    return type(model.__name__ + "Form", (forms.ModelForm,), {"Meta": meta})


def _cell(obj, name):
    value = getattr(obj, name)
    return value() if callable(value) else value


def make_urls(ent):
    model = getattr(app_models, ent["model"])
    form_class = _form_class(ent, model)
    slug = ent["slug"]
    label = ent["label"]

    @login_required
    def listing(request):
        objs = model.objects.all().order_by(*ent.get("order", ["-pk"]))
        rows = [{"pk": o.pk, "cells": [_cell(o, c) for c in ent["columns"]]} for o in objs]
        return render(request, "crud/list.html", {"ent": ent, "rows": rows, "headers": ent["headers"]})

    @login_required
    def create(request):
        form = form_class(request.POST or None)
        if request.method == "POST" and form.is_valid():
            form.save()
            messages.success(request, label + " created.")
            return redirect(slug + "-list")
        return render(request, "crud/form.html", {"ent": ent, "form": form, "heading": "New " + label, "submit": "Create " + label})

    @login_required
    def update(request, pk):
        obj = get_object_or_404(model, pk=pk)
        form = form_class(request.POST or None, instance=obj)
        if request.method == "POST" and form.is_valid():
            form.save()
            messages.success(request, label + " updated.")
            return redirect(slug + "-list")
        return render(request, "crud/form.html", {"ent": ent, "form": form, "heading": "Edit " + label + ": " + str(obj), "submit": "Save changes"})

    @login_required
    def delete(request, pk):
        obj = get_object_or_404(model, pk=pk)
        if request.method == "POST":
            obj.delete()
            messages.success(request, label + " deleted.")
            return redirect(slug + "-list")
        return render(request, "crud/confirm_delete.html", {"ent": ent, "object": obj})

    return [
        path(slug + "/", listing, name=slug + "-list"),
        path(slug + "/new/", create, name=slug + "-create"),
        path(slug + "/<int:pk>/edit/", update, name=slug + "-update"),
        path(slug + "/<int:pk>/delete/", delete, name=slug + "-delete"),
    ]
