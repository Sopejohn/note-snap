from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from .forms import *
from .models import Note
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required
def notes(request):
    notes = Note.objects.filter(user=request.user).order_by('date_updated')
    notes_count = notes.count()
    context = {
        'notes' : notes,
        'notes_count' : notes_count,
    }
    return render(request, 'notes/notes.html', context)

@login_required
def create(request):
    form = NoteForm()

    if request.method == "POST":
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save(commit=False)
            note.user = request.user
            note.save()
            return redirect('notes')
        
        else:
            form = NoteForm()

    context = {'form': form}
    return render(request, 'notes/create.html', context)

@login_required
def delete(request, pk):
    note = get_object_or_404(Note, id=pk, user=request.user)

    if request.method == "POST":
        note.delete()
        return redirect('notes')

    context ={'note': note}
    return render(request, 'notes/delete.html', context)

@login_required
def edit(request, pk):
    note = get_object_or_404(Note, id=pk, user=request.user)
    form = NoteForm(instance=note)

    if request.method == "POST":
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect('notes')

    context = {'form': form}
    return render(request, 'notes/edit.html', context)

@login_required
def download(request, pk):
    note = get_object_or_404(Note, id=pk, user=request.user)
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{note.title}.pdf"'

    p = canvas.Canvas(response)
    
    # Draw things on the PDF. Here's where the PDF generation happens.
    # See the ReportLab documentation for the full list of functionality.
    y = 800
    p.setFont("Helvetica-Bold", 24)
    p.drawString(100, y, note.title)
    y -= 40
    
    p.setFont("Helvetica", 12)
    p.drawString(100, y, f"Created: {note.date_created.strftime('%Y-%m-%d %H:%M')}")
    y -= 20
    p.drawString(100, y, f"Author: {note.user.username}")
    y -= 50
    
    p.setFont("Helvetica", 12)
    
    # Simple text wrapping for description and content
    text = note.description + "\n\n" + note.content
    
    from reportlab.lib.utils import simpleSplit
    lines = simpleSplit(text, "Helvetica", 12, 400)
    
    for line in lines:
        if y < 50:
            p.showPage()
            y = 800
            p.setFont("Helvetica", 12)
            
        p.drawString(100, y, line)
        y -= 15

    p.showPage()
    p.save()
    return response
