import bpy
from bpy.app.handlers import persistent

MODE_COLORS = {
    'OBJECT': (0.24, 0.24, 0.24, 1.0),
    'EDIT': (0.76, 0.30, 0.02, 1.0),
    'SCULPT': (0.10, 0.34, 0.62, 1.0),
    'SCULPT_CURVES': (0.10, 0.34, 0.62, 1.0),
    'POSE': (0.14, 0.46, 0.20, 1.0),
    'WEIGHT_PAINT': (0.42, 0.14, 0.58, 1.0),
    'VERTEX_PAINT': (0.66, 0.18, 0.46, 1.0),
    'TEXTURE_PAINT': (0.62, 0.44, 0.06, 1.0),
    'PARTICLE_EDIT': (0.08, 0.46, 0.46, 1.0),
}

_owner = object()
_original_header = None


def _space():
    return bpy.context.preferences.themes[0].view_3d.space


def _redraw():
    wm = bpy.context.window_manager
    if wm is None:
        return
    for window in wm.windows:
        for area in window.screen.areas:
            if area.type == 'VIEW_3D':
                area.tag_redraw()


def update_header_color():
    obj = getattr(bpy.context, "active_object", None)
    mode = obj.mode if obj else 'OBJECT'
    _space().header = MODE_COLORS.get(mode, MODE_COLORS['OBJECT'])
    _redraw()


def _subscribe():
    bpy.msgbus.clear_by_owner(_owner)
    bpy.msgbus.subscribe_rna(
        key=(bpy.types.Object, "mode"),
        owner=_owner,
        args=(),
        notify=update_header_color,
    )


@persistent
def _on_load_post(*_):
    _subscribe()
    update_header_color()


def register():
    global _original_header
    _original_header = tuple(_space().header)
    _subscribe()
    if _on_load_post not in bpy.app.handlers.load_post:
        bpy.app.handlers.load_post.append(_on_load_post)


def unregister():
    bpy.msgbus.clear_by_owner(_owner)
    if _on_load_post in bpy.app.handlers.load_post:
        bpy.app.handlers.load_post.remove(_on_load_post)
    if _original_header is not None:
        _space().header = _original_header
