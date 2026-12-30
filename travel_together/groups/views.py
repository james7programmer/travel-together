from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import RegisterForm, GroupForm, ChatForm
from .models import TravelGroup, Membership, ChatMessage

def home(request):
    groups = TravelGroup.objects.filter(visibility="public").order_by("-created_at")[:6]
    return render(request, "home.html", {"groups":groups})

def register(request):
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("group_list")
    return render(request, "registration/register.html", {"form":form})

@login_required
def group_list(request):
    query = request.GET.get("q","").strip()
    category = request.GET.get("category","").strip()
    groups = TravelGroup.objects.all().order_by("-created_at")
    # Private groups are discoverable by name but their discussions remain restricted.
    if query: groups = groups.filter(Q(name__icontains=query)|Q(destination__icontains=query))
    if category: groups = groups.filter(category__iexact=category)
    return render(request, "groups/list.html", {"groups":groups,"q":query,"category":category,
        "categories":TravelGroup.objects.values_list("category",flat=True).distinct()})

@login_required
def create_group(request):
    form = GroupForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        group = form.save(commit=False); group.owner = request.user; group.save()
        Membership.objects.create(group=group,user=request.user,status="approved")
        messages.success(request,"Your travel group has been created.")
        return redirect("group_detail",pk=group.pk)
    return render(request,"groups/form.html",{"form":form})

@login_required
def group_detail(request,pk):
    group = get_object_or_404(TravelGroup,pk=pk)
    membership = Membership.objects.filter(group=group,user=request.user).first()
    is_member = bool(membership and membership.status=="approved")
    if group.visibility=="private" and group.owner_id != request.user.id and not is_member:
        # Show basic group information, but not members or chat.
        return render(request,"groups/private_preview.html",{"group":group,"membership":membership})
    members = Membership.objects.filter(group=group,status="approved").select_related("user")
    chat_form = ChatForm()
    if request.method=="POST":
        if not is_member:
            messages.error(request,"You must be an approved member to chat.")
        else:
            chat_form=ChatForm(request.POST)
            if chat_form.is_valid():
                msg=chat_form.save(commit=False); msg.group=group; msg.user=request.user; msg.save()
                return redirect("group_detail",pk=pk)
    return render(request,"groups/detail.html",{"group":group,"membership":membership,"is_member":is_member,
        "members":members,"chat_form":chat_form,"chats":group.messages.select_related("user")})

@login_required
@require_POST
def join_group(request,pk):
    group=get_object_or_404(TravelGroup,pk=pk)
    if group.owner_id==request.user.id:
        messages.info(request,"You own this group.")
    else:
        obj,created=Membership.objects.get_or_create(group=group,user=request.user,defaults={"status":"approved" if group.visibility=="public" else "pending"})
        if not created and obj.status in ("rejected",): obj.status="pending" if group.visibility=="private" else "approved"; obj.save()
        messages.success(request,"You joined the public group." if group.visibility=="public" else "Join request sent.")
    return redirect("group_detail",pk=pk)

@login_required
def manage_requests(request,pk):
    group=get_object_or_404(TravelGroup,pk=pk,owner=request.user)
    requests=Membership.objects.filter(group=group).exclude(user=request.user).select_related("user")
    return render(request,"groups/requests.html",{"group":group,"requests":requests})

@login_required
@require_POST
def update_membership(request,pk,member_id):
    group=get_object_or_404(TravelGroup,pk=pk,owner=request.user)
    membership=get_object_or_404(Membership,pk=member_id,group=group)
    status=request.POST.get("status")
    if status in dict(Membership.STATUS):
        membership.status=status; membership.save()
        messages.success(request,"Member status updated.")
    return redirect("manage_requests",pk=pk)
