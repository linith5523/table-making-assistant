import numpy as np
import matplotlib.pyplot as plt
import plotly.graph_objects as go

# -------------------------------------------------------------------
# MATERIAL COLOR MAPPER FOR 2D AND 3D VISUALS
# -------------------------------------------------------------------
MATERIAL_COLOR_MAP = {
    "Pine Wood (Softwood)": {"2d": "#D2B48C", "3d": "#D2B48C", "opacity": 1.0},    # Light Tan
    "Oak Wood (Hardwood)": {"2d": "#8B5A2B", "3d": "#8B5A2B", "opacity": 1.0},     # Deep Oak Brown
    "Structural Steel": {"2d": "#708090", "3d": "#4A5568", "opacity": 1.0},        # Dark Steel Gray
    "Aluminum Alloy": {"2d": "#B0C4DE", "3d": "#CBD5E0", "opacity": 1.0},          # Metallic Silver
    "Acrylic / Plastic": {"2d": "#4FD1C5", "3d": "#319795", "opacity": 0.85},       # Cyan Plastic
    "Tempered Glass": {"2d": "#E2E8F0", "3d": "#E2E8F0", "opacity": 0.5}           # Translucent Glass
}

def get_material_color(material_name):
    """Returns matching color configuration based on selected material."""
    for mat_key in MATERIAL_COLOR_MAP:
        if mat_key.lower() in material_name.lower():
            return MATERIAL_COLOR_MAP[mat_key]
    # Default fallback color (Wood/Tan)
    return {"2d": "#D2B48C", "3d": "#D2B48C", "opacity": 1.0}


# -------------------------------------------------------------------
# HELPER FUNCTION: DRAW DIMENSION LINES WITH ARROWS AND LABELS
# -------------------------------------------------------------------
def draw_dimension_line(ax, x1, y1, x2, y2, text, offset=0.15, text_offset=0.08, is_vertical=False):
    """Draws standard engineering dimension lines with arrows and measurement text."""
    if not is_vertical:
        # Horizontal Dimension Line
        y_dim = y1 + offset
        ax.plot([x1, x1], [y1, y_dim + 0.05], color="gray", linestyle="--", linewidth=0.8)
        ax.plot([x2, x2], [y2, y_dim + 0.05], color="gray", linestyle="--", linewidth=0.8)
        ax.annotate(
            '', xy=(x1, y_dim), xytext=(x2, y_dim),
            arrowprops=dict(arrowstyle='<->', color='red', lw=1.2)
        )
        ax.text((x1 + x2) / 2, y_dim + text_offset, text, color='red', fontsize=9,
                ha='center', va='bottom', weight='bold')
    else:
        # Vertical Dimension Line
        x_dim = x1 + offset
        ax.plot([x1, x_dim + 0.05], [y1, y1], color="gray", linestyle="--", linewidth=0.8)
        ax.plot([x2, x_dim + 0.05], [y2, y2], color="gray", linestyle="--", linewidth=0.8)
        ax.annotate(
            '', xy=(x_dim, y1), xytext=(x_dim, y2),
            arrowprops=dict(arrowstyle='<->', color='red', lw=1.2)
        )
        ax.text(x_dim + text_offset, (y1 + y2) / 2, text, color='red', fontsize=9,
                ha='left', va='center', weight='bold', rotation=90)


# -------------------------------------------------------------------
# 2D ORTHOGRAPHIC BLUEPRINT GENERATOR (WITH DYNAMIC MATERIAL COLOR)
# -------------------------------------------------------------------
def generate_2d_orthographic_views(shape, length_cm, width_cm, height_cm, thickness_cm, material_name="Wood"):
    """Generates 2D First-Angle Orthographic Views with exact dimension lines and dynamic material coloring."""
    L = length_cm / 100.0
    W = width_cm / 100.0
    H = height_cm / 100.0
    t = thickness_cm / 100.0
    leg_w = 0.05  # Standard leg width (5 cm)

    # Get Material Color
    mat_color = get_material_color(material_name)["2d"]

    fig, axs = plt.subplots(1, 3, figsize=(15, 5))
    fig.suptitle(f"2D Orthographic Projections & Blueprints ({shape.upper()} - {material_name})", fontsize=14, weight='bold')

    # ---------------- 1. FRONT ELEVATION VIEW ----------------
    ax = axs[0]
    ax.set_title("Front Elevation View")
    ax.add_patch(plt.Rectangle((-L / 2, H - t), L, t, facecolor=mat_color, edgecolor='black', lw=1.5))
    ax.add_patch(plt.Rectangle((-L / 2 + 0.05, 0), leg_w, H - t, facecolor='#4A5568', edgecolor='black'))
    ax.add_patch(plt.Rectangle((L / 2 - 0.05 - leg_w, 0), leg_w, H - t, facecolor='#4A5568', edgecolor='black'))
    ax.plot([-L / 2 - 0.2, L / 2 + 0.2], [0, 0], 'k-', lw=2)

    # Measurements
    draw_dimension_line(ax, -L / 2, H, L / 2, H, f"L = {length_cm} cm", offset=0.1, text_offset=0.03)
    draw_dimension_line(ax, L / 2 + 0.05, 0, L / 2 + 0.05, H, f"H = {height_cm} cm", offset=0.1, text_offset=0.03, is_vertical=True)

    ax.set_xlim(-L / 2 - 0.3, L / 2 + 0.4)
    ax.set_ylim(-0.1, H + 0.3)
    ax.set_aspect('equal')
    ax.grid(True, linestyle=':', alpha=0.6)

    # ---------------- 2. TOP PLAN VIEW ----------------
    ax = axs[1]
    ax.set_title("Top Plan View")
    
    if shape in ["Rectangle", "Square"]:
        side_len = L if shape == "Square" else L
        width_len = L if shape == "Square" else W
        ax.add_patch(plt.Rectangle((-side_len / 2, -width_len / 2), side_len, width_len, facecolor=mat_color, edgecolor='black', lw=1.5))
        draw_dimension_line(ax, -side_len / 2, width_len / 2, side_len / 2, width_len / 2, f"L = {length_cm} cm", offset=0.1, text_offset=0.03)
        draw_dimension_line(ax, side_len / 2, -width_len / 2, side_len / 2, width_len / 2, f"W = {width_cm if shape == 'Rectangle' else length_cm} cm", offset=0.1, text_offset=0.03, is_vertical=True)

    elif shape == "Circle":
        r = L / 2
        circle = plt.Circle((0, 0), r, facecolor=mat_color, edgecolor='black', lw=1.5)
        ax.add_patch(circle)
        draw_dimension_line(ax, -r, 0, r, 0, f"Dia = {length_cm} cm", offset=r + 0.1, text_offset=0.03)

    elif shape == "Hexagon":
        r = L / 2
        angles = np.linspace(0, 2 * np.pi, 7)
        hx = r * np.cos(angles)
        hy = r * np.sin(angles)
        ax.fill(hx, hy, facecolor=mat_color, edgecolor='black', lw=1.5)
        draw_dimension_line(ax, -r, r, r, r, f"Span = {length_cm} cm", offset=0.1, text_offset=0.03)

    ax.set_xlim(-L / 2 - 0.3, L / 2 + 0.4)
    ax.set_ylim(-W / 2 - 0.3, W / 2 + 0.3)
    ax.set_aspect('equal')
    ax.grid(True, linestyle=':', alpha=0.6)

    # ---------------- 3. SIDE PROFILE VIEW ----------------
    ax = axs[2]
    ax.set_title("Side Profile View")
    ax.add_patch(plt.Rectangle((-W / 2, H - t), W, t, facecolor=mat_color, edgecolor='black', lw=1.5))
    ax.add_patch(plt.Rectangle((-W / 2 + 0.05, 0), leg_w, H - t, facecolor='#4A5568', edgecolor='black'))
    ax.add_patch(plt.Rectangle((W / 2 - 0.05 - leg_w, 0), leg_w, H - t, facecolor='#4A5568', edgecolor='black'))
    ax.plot([-W / 2 - 0.2, W / 2 + 0.2], [0, 0], 'k-', lw=2)

    # Measurements
    draw_dimension_line(ax, -W / 2, H, W / 2, H, f"W = {width_cm} cm", offset=0.1, text_offset=0.03)
    draw_dimension_line(ax, W / 2 + 0.05, H - t, W / 2 + 0.05, H, f"t = {thickness_cm} cm", offset=0.1, text_offset=0.03, is_vertical=True)

    ax.set_xlim(-W / 2 - 0.3, W / 2 + 0.4)
    ax.set_ylim(-0.1, H + 0.3)
    ax.set_aspect('equal')
    ax.grid(True, linestyle=':', alpha=0.6)

    plt.tight_layout()
    return fig


# -------------------------------------------------------------------
# 3D INTERACTIVE CAD MODEL GENERATOR (WITH DYNAMIC MATERIAL COLOR)
# -------------------------------------------------------------------
def generate_interactive_3d_desk(shape, length_cm, width_cm, height_cm, thickness_cm, camera_view="Isometric", material_name="Wood"):
    """Generates an interactive 3D CAD model with material-driven coloring."""
    L = length_cm / 100.0
    W = width_cm / 100.0
    H = height_cm / 100.0
    t = thickness_cm / 100.0
    leg_w = 0.05

    # Get Material Color & Opacity
    mat_cfg = get_material_color(material_name)
    mat_color_3d = mat_cfg["3d"]
    mat_opacity = mat_cfg["opacity"]

    fig = go.Figure()

    # --- 1. TABLETOP MESH GEOMETRY ---
    if shape in ["Rectangle", "Square"]:
        sl = L if shape == "Square" else L
        sw = L if shape == "Square" else W
        x_top = [-sl/2, sl/2, sl/2, -sl/2, -sl/2, sl/2, sl/2, -sl/2]
        y_top = [-sw/2, -sw/2, sw/2, sw/2, -sw/2, -sw/2, sw/2, sw/2]
        z_top = [H-t, H-t, H-t, H-t, H, H, H, H]
        i = [7, 0, 0, 0, 4, 4, 1, 1, 2, 2, 3, 3]
        j = [4, 5, 1, 2, 5, 6, 2, 3, 3, 7, 7, 4]
        k = [0, 1, 2, 3, 6, 7, 6, 7, 7, 4, 4, 0]
        fig.add_trace(go.Mesh3d(x=x_top, y=y_top, z=z_top, i=i, j=j, k=k, color=mat_color_3d, name=f'Top ({material_name})', opacity=mat_opacity))

    elif shape == "Circle":
        r = L / 2
        theta = np.linspace(0, 2*np.pi, 30)
        x_c = r * np.cos(theta)
        y_c = r * np.sin(theta)
        z_bot = np.full_like(x_c, H - t)
        z_top = np.full_like(x_c, H)
        fig.add_trace(go.Scatter3d(x=x_c, y=y_c, z=z_top, mode='lines', line=dict(color=mat_color_3d, width=6), name=f'Circular Top ({material_name})'))
        fig.add_trace(go.Scatter3d(x=x_c, y=y_c, z=z_bot, mode='lines', line=dict(color=mat_color_3d, width=3), showlegend=False))

    elif shape == "Hexagon":
        r = L / 2
        angles = np.linspace(0, 2*np.pi, 7)
        hx = r * np.cos(angles)
        hy = r * np.sin(angles)
        hz_top = np.full_like(hx, H)
        hz_bot = np.full_like(hx, H - t)
        fig.add_trace(go.Scatter3d(x=hx, y=hy, z=hz_top, mode='lines', line=dict(color=mat_color_3d, width=6), name=f'Hexagonal Top ({material_name})'))
        fig.add_trace(go.Scatter3d(x=hx, y=hy, z=hz_bot, mode='lines', line=dict(color=mat_color_3d, width=3), showlegend=False))

    # --- 2. LEGS MESH GEOMETRY ---
    leg_offsets = [
        (-L/2 + 0.05, -W/2 + 0.05),
        (L/2 - 0.05 - leg_w, -W/2 + 0.05),
        (-L/2 + 0.05, W/2 - 0.05 - leg_w),
        (L/2 - 0.05 - leg_w, W/2 - 0.05 - leg_w)
    ]
    for lx, ly in leg_offsets:
        lx_arr = [lx, lx+leg_w, lx+leg_w, lx, lx, lx+leg_w, lx+leg_w, lx]
        ly_arr = [ly, ly, ly+leg_w, ly+leg_w, ly, ly, ly+leg_w, ly+leg_w]
        lz_arr = [0, 0, 0, 0, H-t, H-t, H-t, H-t]
        fig.add_trace(go.Mesh3d(
            x=lx_arr, y=ly_arr, z=lz_arr,
            i=[7, 0, 0, 0, 4, 4, 1, 1, 2, 2, 3, 3],
            j=[4, 5, 1, 2, 5, 6, 2, 3, 3, 7, 7, 4],
            k=[0, 1, 2, 3, 6, 7, 6, 7, 7, 4, 4, 0],
            color='#4A5568', opacity=0.9, name='Leg'
        ))

    # --- 3. CAMERA PRESET VIEWS ---
    camera_dict = {
        "Isometric": dict(eye=dict(x=1.5, y=1.5, z=1.2)),
        "Front View": dict(eye=dict(x=0, y=-2.2, z=0)),
        "Top View": dict(eye=dict(x=0, y=0, z=2.5)),
        "Side View": dict(eye=dict(x=2.2, y=0, z=0))
    }

    fig.update_layout(
        scene=dict(
            xaxis=dict(title='Length (m)'),
            yaxis=dict(title='Width (m)'),
            zaxis=dict(title='Height (m)'),
            aspectmode='data',
            camera=camera_dict.get(camera_view, camera_dict["Isometric"])
        ),
        margin=dict(l=0, r=0, b=0, t=30),
        height=500
    )
    return fig