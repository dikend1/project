from django import template
from menu.models import Menu, MenuItem
from django.urls import resolve

register = template.Library()


@register.inclusion_tag('menu/draw_menu.html', takes_context=True)
def draw_menu(context, menu_name):
    try:
        menu = Menu.objects.prefetch_related('items__children').get(name=menu_name)
    except Menu.DoesNotExist:
        return {'menu_items': []}

    current_path = context['request'].path
    items = menu.items.all()
    item_dict = {item.id: item for item in items}

    active_item = None
    for item in items:
        if item.get_url() == current_path:
            active_item = item
            break

    tree = []
    for item in items:
        if item.parent is None:
            tree.append(item)

    def build_tree(item):
        children = [child for child in items if child.parent_id == item.id]
        return {'item': item, 'children': [build_tree(c) for c in children]}

    def get_parents(item):
        parents = []
        while item and item.parent_id:
            item = item_dict.get(item.parent_id)
            if item:
                parents.append(item)
        return parents

    expanded_items = set()
    if active_item:
        expanded_items.update([i.id for i in get_parents(active_item)])
        expanded_items.add(active_item.id)
        # Добавить детей активного пункта
        children_of_active = [child for child in items if child.parent_id == active_item.id]
        expanded_items.update([c.id for c in children_of_active])

    return {
        'tree': [build_tree(i) for i in tree],
        'active_item': active_item,
        'expanded_items': expanded_items,
        'request': context['request'],
    }
