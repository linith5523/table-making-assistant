import streamlit as st
import os

# Import custom calculation and graphics engines
from calc_engine import analyze_desk_structure, MATERIAL_PROPERTIES
from graphics_engine import generate_2d_orthographic_views, generate_interactive_3d_desk

# Streamlit Page Configuration
st.set_page_config(
    page_title="Foldable Desk Design Assistant",
    page_icon="📐",
    layout="wide"
)

# Header Title
st.title("📐 Foldable Study Desk Design Assistant")
st.markdown("**Engineering Graphics + Mechanical Analysis + Safety Hazard Predictor**")
st.markdown("---")


# ------------------- DIALOG (POP-UP MANUAL WITH COLOR HIGHLIGHTING) -------------------
@st.dialog("📖 Theory, Definitions & Formulas Reference Manual", width="large")
def show_definitions_manual():
    st.markdown("""
    This reference manual provides complete theoretical background and explains how each engineering and graphics term is utilized in this project.
    
    ---
    
    ### 1. Mechanical & Structural Engineering Terms
    
    * **Applied Load ($P$):**
      * **Theory:** The total external downward force acting on the structure. Mass ($\text{kg}$) is converted to force ($\text{Newtons, N}$) using gravity ($g = 9.81\text{ m/s}^2$).
      * **Formula:** $P = \\text{mass (kg)} \\times 9.81$
      * <div style="background-color: #FFF3CD; color: #856404; padding: 6px 12px; border-radius: 6px; margin-top: 4px;"><b>📌 Project Usage:</b> Takes the weight slider input and converts it into Newtons for force calculations.</div>
    
    * **Bending Moment ($M$):**
      * **Theory:** The rotational bending force produced in the center of a simply supported structure under load.
      * **Formula:** $M = \\frac{P \\cdot L}{4}$
      * <div style="background-color: #FFF3CD; color: #856404; padding: 6px 12px; border-radius: 6px; margin-top: 4px;"><b>📌 Project Usage:</b> Calculates center-span bending force based on user-selected length ($L$) and load ($P$).</div>
    
    * **Moment of Inertia ($I$):**
      * **Theory:** Measures a cross-section's geometric resistance to bending. Tabletop thickness ($t$) is cubed ($t^3$), making thickness crucial for rigidity.
      * **Formula:** $I = \\frac{W \\cdot t^3}{12}$
      * <div style="background-color: #FFF3CD; color: #856404; padding: 6px 12px; border-radius: 6px; margin-top: 4px;"><b>📌 Project Usage:</b> Uses tabletop width ($W$) and thickness ($t$) to compute geometric bending resistance.</div>
    
    * **Flexural / Bending Stress ($\\sigma$):**
      * **Theory:** Internal compression and tension forces induced inside the tabletop material when loaded.
      * **Formula:** $\\sigma = \\frac{M \\cdot y}{I}$ (where $y = \\frac{t}{2}$)
      * <div style="background-color: #FFF3CD; color: #856404; padding: 6px 12px; border-radius: 6px; margin-top: 4px;"><b>📌 Project Usage:</b> Computes maximum stress at the tabletop surface under the current weight.</div>
    
    * **Yield Strength ($\\sigma_y$):**
      * **Theory:** The maximum stress limit a material can withstand before permanently deforming or snapping.
      * <div style="background-color: #FFF3CD; color: #856404; padding: 6px 12px; border-radius: 6px; margin-top: 4px;"><b>📌 Project Usage:</b> Fetches yield limits from <code>MATERIAL_PROPERTIES</code> (e.g., Pine ~35 MPa, Steel ~250 MPa) to evaluate structural failure.</div>
    
    * **Factor of Safety (FoS):**
      * **Theory:** The ratio measuring how many times stronger the desk is than the applied stress.
      * **Formula:** $\\text{FoS} = \\frac{\\text{Yield Strength}}{\\sigma}$
      * <div style="background-color: #FFF3CD; color: #856404; padding: 6px 12px; border-radius: 6px; margin-top: 4px;"><b>📌 Project Usage:</b> Determines structural status (<b>🟢 SAFE</b>, <b>🟡 WARNING</b>, or <b>🔴 DANGER</b>).</div>
    
    ---
    
    ### 2. Geometry, Ergonomics & Safety Hazard Terms
    
    * **Ergonomic Desk Height:**
      * **Theory:** Designing desk dimensions to fit human body proportions for comfortable sitting posture.
      * **Formula:** $\\text{Ideal Height} \\approx \\text{User Height (cm)} \\times 0.43$
      * <div style="background-color: #D1ECF1; color: #0C5460; padding: 6px 12px; border-radius: 6px; margin-top: 4px;"><b>📌 Project Usage:</b> Compares user height with selected desk height to score ergonomic comfort.</div>
    
    * **Slenderness / Aspect Ratio:**
      * **Theory:** Ratio of span length relative to tabletop thickness ($\\frac{L}{t}$). High ratios ($>50$) lead to center sagging.
      * <div style="background-color: #D1ECF1; color: #0C5460; padding: 6px 12px; border-radius: 6px; margin-top: 4px;"><b>📌 Project Usage:</b> Warns users to increase tabletop thickness if the span is too long and thin.</div>
    
    * **Sharp Corner Hazard:**
      * **Theory:** Unrounded 90° edges on hard materials like steel or aluminum create contact points and injury risks.
      * <div style="background-color: #D1ECF1; color: #0C5460; padding: 6px 12px; border-radius: 6px; margin-top: 4px;"><b>📌 Project Usage:</b> Triggers a warning when rectangular/square shapes are built with metals, recommending rounded corners ($R \\ge 15\\text{ mm}$).</div>
    
    ---
    
    ### 3. Engineering Graphics & CAD Terms
    
    * **Orthographic Projection:**
      * **Theory:** A technique projecting a 3D object onto flat 2D planes from perpendicular angles (Front, Top, Side).
      * <div style="background-color: #D4EDDA; color: #155724; padding: 6px 12px; border-radius: 6px; margin-top: 4px;"><b>📌 Project Usage:</b> Renders First-Angle 2D blueprints with dimension lines in Tab 2.</div>
    
    * **Front / Top / Side Views:**
      * **Front Elevation:** Displays total height ($H$) and leg clearance.
      * **Top Plan:** Displays length ($L$), width ($W$), and tabletop shape profile.
      * **Side Profile:** Displays leg depth and tabletop thickness ($t$).
    
    * **Isometric 3D CAD View:**
      * **Theory:** Displays length, width, and height simultaneously on a 2D screen without perspective distortion.
      * <div style="background-color: #D4EDDA; color: #155724; padding: 6px 12px; border-radius: 6px; margin-top: 4px;"><b>📌 Project Usage:</b> Generates an interactive 3D model using Plotly in Tab 1.</div>
    
    * **Cartesian Coordinates ($x, y, z$):**
      * **Theory:** The 3D grid coordinate system representing space ($x$: length, $y$: width, $z$: height).
      * <div style="background-color: #D4EDDA; color: #155724; padding: 6px 12px; border-radius: 6px; margin-top: 4px;"><b>📌 Project Usage:</b> Calculates exact vertex points to draw the desk legs and tabletop in CAD.</div>
    
    * **Circle & Polygon Geometry:**
      * **Circle:** $(x - x_0)^2 + (y - y_0)^2 = R^2$
      * **Hexagon:** $x_i = R \\cdot \\cos\\left(\\frac{2\\pi \\cdot i}{6}\\right), \\quad y_i = R \\cdot \\sin\\left(\\frac{2\\pi \\cdot i}{6}\\right)$
      * <div style="background-color: #D4EDDA; color: #155724; padding: 6px 12px; border-radius: 6px; margin-top: 4px;"><b>📌 Project Usage:</b> Used by graphics functions to render non-rectangular tabletops dynamically.</div>
    """, unsafe_allow_html=True)


# ------------------- SIDEBAR INPUT CONTROLS -------------------
st.sidebar.header("🕹️ Parameter Controls")

# Dropdown for selecting Tabletop Shape
desk_shape = st.sidebar.selectbox("Desk Shape", ["Rectangle", "Square", "Circle", "Hexagon"])

# Sliders for Desk Geometry
length_cm = st.sidebar.slider("Desk Length / Diameter (L) [cm]", min_value=60, max_value=180, value=120, step=5)
width_cm = st.sidebar.slider("Desk Width (W) [cm]", min_value=40, max_value=90, value=60, step=5)
height_cm = st.sidebar.slider("Desk Height (H) [cm]", min_value=60, max_value=90, value=75, step=1)
thickness_cm = st.sidebar.slider("Tabletop Thickness (t) [cm]", min_value=1.0, max_value=5.0, value=1.5, step=0.5)

st.sidebar.markdown("---")

# Load and Material Selections
load_kg = st.sidebar.slider("Expected Load / Weight (P) [kg]", min_value=5, max_value=150, value=50, step=5)
selected_material = st.sidebar.selectbox("Tabletop Material", list(MATERIAL_PROPERTIES.keys()))

st.sidebar.markdown("---")
user_height_cm = st.sidebar.slider("Target User Height [cm]", min_value=140, max_value=200, value=170, step=5)

# Run Live Structural Engineering Calculations
calc_results = analyze_desk_structure(length_cm, width_cm, thickness_cm, load_kg, selected_material)
fos = calc_results['factor_of_safety']
stress = calc_results['stress_mpa']
yield_strength = MATERIAL_PROPERTIES[selected_material]['yield_strength']

# Determine Structural Status Category
if fos < 1.0:
    status_label = "🔴 DANGER (FAILURE)"
    status_color = "red"
elif fos < 1.5:
    status_label = "🟡 WARNING (MARGINAL)"
    status_color = "orange"
else:
    status_label = "🟢 SAFE"
    status_color = "green"

# Detect Sharp Corner Hazard for Metal Materials
is_metal = "steel" in selected_material.lower() or "aluminum" in selected_material.lower()
is_sharp_shape = desk_shape in ["Rectangle", "Square"]
corner_hazard = is_metal and is_sharp_shape

# ------------------- TOP METRIC DASHBOARD BADGES + MANUAL BUTTON -------------------
col1, col2, col3, col4, col5 = st.columns([1, 1, 1, 1, 1])

with col1:
    st.metric("Factor of Safety (FoS)", f"{fos}")
with col2:
    st.metric("Structural Status", status_label)
with col3:
    st.metric("Max Bending Stress", f"{stress} MPa")
with col4:
    corner_status = "⚠️ SHARP METAL CORNERS" if corner_hazard else "✅ CORNERS SAFE"
    st.metric("Corner Hazard", corner_status)
with col5:
    st.write(" ") # Padding space to align vertically with metrics
    if st.button("📖 Theory & Formulas", use_container_width=True):
        show_definitions_manual()

# Display Top Alert Banners
if fos < 1.0:
    st.error(f"🚨 **STRUCTURAL DANGER DETECTED!** The applied load ({load_kg} kg) produces bending stress ({stress} MPa) that exceeds {selected_material}'s yield strength ({yield_strength} MPa). Table will crack or collapse!")
elif corner_hazard:
    st.warning(f"⚠️ **ERGONOMIC HAZARD:** Fabricating a {desk_shape} tabletop from **{selected_material}** creates sharp 90° metal corners, posing injury risks during folding and handling.")

st.markdown("---")

# Initialize camera session state
if "cam_preset" not in st.session_state:
    st.session_state.cam_preset = "Isometric"

# ------------------- MAIN INTERACTIVE TABS -------------------
tab_3d, tab_2d, tab_mech, tab_condition = st.tabs([
    "🎥 3D Interactive CAD Viewer",
    "📐 2D Orthographic Blueprints",
    "⚙️ Mechanical Engineering & Math",
    "📊 Condition & Safety Predictor"
])

# ----- TAB 1: 3D INTERACTIVE CAD MODEL -----
with tab_3d:
    st.subheader(f"Interactive 3D Desk CAD View ({desk_shape} Shape)")
    st.write("Use camera buttons below or click-and-drag directly on the 3D model to rotate and inspect from any angle.")
    
    # Camera Presets
    btn_col1, btn_col2, btn_col3, btn_col4 = st.columns(4)
    
    if btn_col1.button("🎥 3D Isometric View", use_container_width=True):
        st.session_state.cam_preset = "Isometric"
    if btn_col2.button("📐 Front View", use_container_width=True):
        st.session_state.cam_preset = "Front View"
    if btn_col3.button("🔝 Top View", use_container_width=True):
        st.session_state.cam_preset = "Top View"
    if btn_col4.button("⬅️ Side View", use_container_width=True):
        st.session_state.cam_preset = "Side View"

    # Generates dynamic 3D plot passing shape and live slider inputs
    fig_3d = generate_interactive_3d_desk(
        desk_shape, length_cm, width_cm, height_cm, thickness_cm, 
        camera_view=st.session_state.cam_preset
    )
    st.plotly_chart(fig_3d, use_container_width=True)

# ----- TAB 2: 2D ORTHOGRAPHIC BLUEPRINTS -----
with tab_2d:
    st.subheader(f"Standard 2D Engineering Graphics (Orthographic Projections - {desk_shape})")
    st.write("Renders standard First-Angle Orthographic views: Front Elevation, Top Plan, and Side Profile with standard dimensioning lines.")
    
    # Generates dynamic 2D drawing passing shape and live slider inputs
    fig_2d = generate_2d_orthographic_views(desk_shape, length_cm, width_cm, height_cm, thickness_cm)
    st.pyplot(fig_2d)

# ----- TAB 3: MECHANICAL ENGINEERING & MATH THEORY -----
with tab_mech:
    st.subheader("⚙️ Basic Mechanical Engineering & Formulas")
    
    st.markdown(f"""
    ### 1. Bending Moment Formula
    For a central point load $P$, the maximum bending moment $M$ at the center span is:
    $$M = \\frac{{P \\cdot L}}{{4}}$$
    * **Applied Load ($P$):** {load_kg * 9.81:.2f} N ({load_kg} kg)
    * **Length ($L$):** {length_cm / 100.0:.2f} m
    * **Calculated Moment ($M$):** **{calc_results['bending_moment_nm']} N·m**

    ---

    ### 2. Moment of Inertia ($I$) & Flexural Stress ($\\sigma$)
    The rectangular cross-section resistance to bending is given by:
    $$I = \\frac{{W \\cdot t^3}}{{12}}$$
    $$\\sigma = \\frac{{M \\cdot y}}{{I}}$$
    * **Selected Material:** {selected_material}
    * **Material Yield Strength:** {yield_strength} MPa
    * **Calculated Stress ($\\sigma$):** **{stress} MPa**

    ---

    ### 3. Factor of Safety (FoS)
    $$\\text{{FoS}} = \\frac{{\\text{{Yield Strength}}}}{{\\sigma}}$$
    * **Current Factor of Safety:** **{fos}**
    * **Status:** `{status_label}`
    """)

# ----- TAB 4: CONDITION & SAFETY PREDICTOR -----
with tab_condition:
    st.subheader("📊 Dynamic Table Condition & Safety Hazard Analysis")
    st.write("Click the button below to run a complete real-time evaluation covering structural safety, sitting limits, and ergonomic corner hazards.")

    if st.button("📊 Analyze Table Condition", use_container_width=True):
        
        # --- DYNAMIC MULTI-FACTOR SAFETY PERCENTAGE CALCULATION ---
        stress_ratio = stress / yield_strength if yield_strength > 0 else 1.0
        stress_score = max(0, 60 * (1 - stress_ratio))
        
        slenderness = length_cm / thickness_cm
        stiffness_score = max(0, 25 * (1 - (slenderness / 120)))
        
        ideal_desk_height = user_height_cm * 0.43
        height_diff = abs(height_cm - ideal_desk_height)
        ergo_score = max(0, 15 - (height_diff * 1.5))
        
        # Total Computed Safety Score (5% to 100%)
        total_safety_score = int(round(stress_score + stiffness_score + ergo_score))
        total_safety_score = min(100, max(5, total_safety_score))

        st.markdown("---")
        
        # Safety Score Badge & Visual Bar
        st.write(f"### 🛡️ Calculated Structural Health: **{total_safety_score}%**")
        st.progress(total_safety_score / 100.0)
        
        st.markdown("---")
        
        # DYNAMIC SITTING SAFETY VERDICT
        st.write("### 🛋️ Is the Table Safe to Sit On?")
        
        adult_load_kg = 75.0
        sitting_calc = analyze_desk_structure(length_cm, width_cm, thickness_cm, adult_load_kg, selected_material)
        sitting_fos = sitting_calc['factor_of_safety']
        
        if fos >= 1.5 and sitting_fos >= 1.5:
            st.success(f"🟢 **YES, HIGHLY SAFE TO SIT ON!** The table ({selected_material}, {thickness_cm} cm thick) safely supports adult weight (~75 kg) with a Factor of Safety of {sitting_fos}.")
        elif fos >= 1.0 and sitting_fos >= 1.0:
            st.warning(f"🟡 **MARGINAL / USE WITH CAUTION.** Safe for normal desk loads ({load_kg} kg). Sitting directly in the middle drops the FoS to **{sitting_fos}**, which may cause sagging over time.")
        else:
            st.error(f"🔴 **DANGER! UNSAFE TO SIT OR PLACE HEAVY LOADS!** Under {load_kg} kg load, the bending stress ({stress} MPa) exceeds {selected_material}'s yield strength ({yield_strength} MPa). Immediate risk of structural failure.")

        st.markdown("---")
        
        # SHARP CORNER SAFETY ANALYSIS
        st.write("### 📐 Ergonomic Corner Hazard Evaluation")
        if corner_hazard:
            st.error(f"🔴 **HIGH CORNER INJURY RISK:** You have chosen **{selected_material}** with a **{desk_shape}** profile. Unrounded 90° metal corners present high sharp-edge laceration risks when carrying or folding the desk.")
        elif is_sharp_shape:
            st.info(f"ℹ️ **MODERATE CORNER HAZARD:** Wooden/Plastic {desk_shape} tops are less dangerous than metal, but chamfered or rounded edges are recommended for comfortable armrests.")
        else:
            st.success(f"🟢 **NO SHARP CORNER HAZARD:** The **{desk_shape}** shape naturally removes sharp 90° corners, making it safer for handling and folding.")

        st.markdown("---")
        
        # DYNAMIC TAILORED SUGGESTIONS
        st.write("### 💡 Dynamic Design Betterments & Improvements")
        improvements = []
        
        if fos < 1.0:
            improvements.append(f"🔴 **CRITICAL FIX:** Increase tabletop thickness to at least **{thickness_cm + 1.0:.1f} cm** or reduce load to prevent structural collapse.")
        elif fos < 1.5:
            improvements.append(f"🟡 **STRENGTHEN STRUCTURE:** Table is operating close to its limit. Upgrade material from **{selected_material}** to **Structural Steel** or increase thickness.")
        
        if corner_hazard:
            improvements.append("📐 **CORNER SAFETY FIX:** Specify **Filleted / Rounded Corners (Radius R ≥ 15 mm)** in engineering drawings or install rubber edge guards to eliminate sharp metal edges.")
            
        if slenderness > 50:
            improvements.append(f"📏 **REDUCE FLEX:** High span ratio ({slenderness:.1f}). Increase thickness from {thickness_cm} cm to {thickness_cm + 0.5:.1f} cm to prevent center sagging.")

        if height_diff > 5.0:
            improvements.append(f"🧍 **ERGONOMIC HEIGHT ADJUSTMENT:** Ideal desk height for a {user_height_cm} cm user is ~{ideal_desk_height:.0f} cm (Current: {height_cm} cm). Adjust height for better posture.")

        if not improvements:
            improvements.append("✅ **EXCELLENT DESIGN:** Parameters offer top-tier safety, zero sharp edge hazards, and optimal ergonomic comfort!")

        for imp in improvements:
            st.markdown(f"- {imp}")