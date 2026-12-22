
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="DAYVERSE | Your Imaginary World",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------------
# APPLICATION STYLING
# ------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Outfit', sans-serif;
}

.stApp {
    background:
      radial-gradient(circle at 80% 5%, #30205a 0%, transparent 35%),
      linear-gradient(135deg, #090b1b, #15122d 60%, #10152b);
    color: white;
}

section[data-testid="stSidebar"] {
    background: #101329;
    border-right: 1px solid #343052;
}

h1, h2, h3 {
    color: #ffffff !important;
}

.dayverse-subtitle {
    color: #aaa9cb;
    font-size: 15px;
}

.room-card {
    background: linear-gradient(135deg, #242044, #171a35);
    border: 1px solid #49416f;
    padding: 18px;
    border-radius: 15px;
    min-height: 120px;
}

.room-icon {
    font-size: 30px;
}

.room-name {
    font-size: 19px;
    font-weight: 700;
    margin-top: 8px;
}

.room-desc {
    font-size: 12px;
    color: #c1bddb;
}

div.stButton > button {
    border-radius: 10px;
    border: 1px solid #7860b5;
    background: #35265b;
    color: white;
    font-weight: 600;
}

div.stButton > button:hover {
    background: #60449a;
    border-color: #b9a1ff;
    color: white;
}
</style>
""", unsafe_allow_html=True)


# ------------------------------
# SESSION STATE
# ------------------------------

if "selected_room" not in st.session_state:
    st.session_state.selected_room = "My Fantasy World"

if "username" not in st.session_state:
    st.session_state.username = "Dream Explorer"


# ------------------------------
# SIDEBAR
# ------------------------------

with st.sidebar:

    st.markdown("# 🌌 DAYVERSE")
    st.caption("YOUR PRIVATE IMAGINARY UNIVERSE")

    st.divider()

    st.markdown("### 🧭 Navigation")

    menu = [
        "My Fantasy World",
        "Happy Replay ❤️",
        "Anger Arena 🔥",
        "Comfort Zone 💙",
        "Comedy Battle 😂",
        "Character Studio 🎭",
        "Memory Collector 📖",
        "Time Machine ⏳",
        "My Profile 👤"
    ]

    selected = st.radio(
        "Explore",
        menu,
        index=menu.index(st.session_state.selected_room)
        if st.session_state.selected_room in menu else 0
    )

    st.session_state.selected_room = selected

    st.divider()

    st.markdown("### ✨ Explorer")
    st.write(st.session_state.username)

    st.caption("Your world is private.")


# ------------------------------
# HEADER
# ------------------------------

st.markdown("# 🌌 Welcome to DAYVERSE")

st.markdown(
    '<p class="dayverse-subtitle">'
    'Real-life moments end. Your imaginary world begins.'
    '</p>',
    unsafe_allow_html=True
)

st.write("")


# ------------------------------
# 3D FANTASY WORLD
# ------------------------------

if st.session_state.selected_room == "My Fantasy World":

    st.markdown("## 🏝️ Explore your fantasy island")

    st.info(
        "Use W, A, S, D or the arrow keys to move your character. "
        "Move around the magical island and discover the portals."
    )

    fantasy_world = r"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="UTF-8">
    <style>
      body {
        margin: 0;
        overflow: hidden;
        background: #090b20;
      }
      canvas {
        display: block;
      }
      #help {
        position: absolute;
        left: 14px;
        bottom: 12px;
        color: white;
        font-family: Arial;
        background: rgba(12,12,35,.7);
        padding: 10px 14px;
        border-radius: 10px;
        font-size: 12px;
      }
      #status {
        position: absolute;
        top: 12px;
        left: 14px;
        color: #fff;
        font-family: Arial;
        background: rgba(12,12,35,.7);
        padding: 9px 13px;
        border-radius: 10px;
        font-size: 12px;
      }
    </style>
    </head>

    <body>

    <div id="status">🌌 DAYVERSE — Fantasy Island</div>
    <div id="help">WASD / Arrow Keys = Move | Explore the portals</div>

    <script type="module">

    import * as THREE from
    'https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js';

    // Scene
    const scene = new THREE.Scene();
    scene.background = new THREE.Color(0x10102d);
    scene.fog = new THREE.Fog(0x10102d, 22, 65);

    // Camera
    const camera = new THREE.PerspectiveCamera(
        60,
        window.innerWidth / window.innerHeight,
        0.1,
        100
    );

    camera.position.set(0, 7, 12);

    // Renderer
    const renderer = new THREE.WebGLRenderer({
        antialias: true
    });

    renderer.setPixelRatio(
        Math.min(window.devicePixelRatio, 2)
    );

    renderer.setSize(
        window.innerWidth,
        window.innerHeight
    );

    renderer.shadowMap.enabled = true;
    renderer.shadowMap.type = THREE.PCFSoftShadowMap;

    document.body.appendChild(renderer.domElement);

    // Lights
    const ambient = new THREE.AmbientLight(
        0xffffff, 1.5
    );

    scene.add(ambient);

    const sunlight = new THREE.DirectionalLight(
        0xffffff, 2
    );

    sunlight.position.set(8, 15, 8);
    sunlight.castShadow = true;
    scene.add(sunlight);

    // Main floating island
    const islandGeometry = new THREE.CylinderGeometry(
        15, 12, 1.5, 64
    );

    const islandMaterial = new THREE.MeshStandardMaterial({
        color: 0x354c76,
        roughness: 0.8
    });

    const island = new THREE.Mesh(
        islandGeometry,
        islandMaterial
    );

    island.position.y = -1;
    island.receiveShadow = true;
    scene.add(island);

    // Island top
    const ground = new THREE.Mesh(
        new THREE.CircleGeometry(14.8, 64),
        new THREE.MeshStandardMaterial({
            color: 0x334e62,
            roughness: 0.9
        })
    );

    ground.rotation.x = -Math.PI / 2;
    ground.position.y = -0.2;
    ground.receiveShadow = true;
    scene.add(ground);

    // Decorative glowing crystals
    for (let i = 0; i < 28; i++) {

        const crystal = new THREE.Mesh(
            new THREE.OctahedronGeometry(
                0.18 + Math.random() * 0.22
            ),
            new THREE.MeshStandardMaterial({
                color: 0x80dfff,
                emissive: 0x174a88,
                emissiveIntensity: 1.5
            })
        );

        const angle = Math.random() * Math.PI * 2;
        const radius = 8 + Math.random() * 5;

        crystal.position.set(
            Math.cos(angle) * radius,
            0.2,
            Math.sin(angle) * radius
        );

        scene.add(crystal);
    }

    // Floating stars
    const starsGeometry = new THREE.BufferGeometry();
    const starPositions = [];

    for (let i = 0; i < 450; i++) {
        starPositions.push(
            (Math.random() - 0.5) * 80,
            Math.random() * 25 + 2,
            (Math.random() - 0.5) * 80
        );
    }

    starsGeometry.setAttribute(
        'position',
        new THREE.Float32BufferAttribute(
            starPositions, 3
        )
    );

    const stars = new THREE.Points(
        starsGeometry,
        new THREE.PointsMaterial({
            color: 0xffffff,
            size: 0.12
        })
    );

    scene.add(stars);

    // Portal creation
    function createPortal(x, z, color, label) {

        const group = new THREE.Group();

        const ring = new THREE.Mesh(
            new THREE.TorusGeometry(1.25, 0.16, 16, 80),
            new THREE.MeshStandardMaterial({
                color: color,
                emissive: color,
                emissiveIntensity: 2
            })
        );

        ring.rotation.x = Math.PI / 2;
        group.add(ring);

        const inner = new THREE.Mesh(
            new THREE.CircleGeometry(1.08, 48),
            new THREE.MeshBasicMaterial({
                color: color,
                transparent: true,
                opacity: 0.3,
                side: THREE.DoubleSide
            })
        );

        group.add(inner);

        const base = new THREE.Mesh(
            new THREE.CylinderGeometry(
                1.5, 1.5, 0.25, 32
            ),
            new THREE.MeshStandardMaterial({
                color: color,
                emissive: color,
                emissiveIntensity: 0.4
            })
        );

        base.position.y = -1.4;
        group.add(base);

        group.position.set(x, 1.3, z);
        group.userData.label = label;

        scene.add(group);

        return group;
    }

    const portals = [
        createPortal(-7, -5, 0xff65c9, "Happy Replay"),
        createPortal(7, -5, 0xff642e, "Anger Arena"),
        createPortal(-7, 5, 0x42aaff, "Comfort Zone"),
        createPortal(7, 5, 0xffd34d, "Comedy Battle")
    ];

    // Character
    const player = new THREE.Group();

    const bodyMaterial = new THREE.MeshStandardMaterial({
        color: 0x9b7aff,
        roughness: 0.6
    });

    const skinMaterial = new THREE.MeshStandardMaterial({
        color: 0xffc9a5
    });

    const body = new THREE.Mesh(
        new THREE.CapsuleGeometry(0.38, 0.7, 4, 12),
        bodyMaterial
    );

    body.position.y = 1.0;
    body.castShadow = true;
    player.add(body);

    const head = new THREE.Mesh(
        new THREE.SphereGeometry(0.38, 24, 24),
        skinMaterial
    );

    head.position.y = 1.85;
    player.add(head);

    const hair = new THREE.Mesh(
        new THREE.SphereGeometry(
            0.39, 24, 16, 0, Math.PI * 2, 0, Math.PI / 2
        ),
        new THREE.MeshStandardMaterial({
            color: 0x24152f
        })
    );

    hair.position.y = 2.02;
    player.add(hair);

    // Arms
    const armGeometry = new THREE.CapsuleGeometry(
        0.12, 0.52, 4, 8
    );

    for (let side of [-1, 1]) {

        const arm = new THREE.Mesh(
            armGeometry,
            skinMaterial
        );

        arm.position.set(side * 0.48, 1.12, 0);
        arm.rotation.z = side * -0.18;
        player.add(arm);
    }

    // Legs
    for (let side of [-1, 1]) {

        const leg = new THREE.Mesh(
            new THREE.CapsuleGeometry(
                0.14, 0.48, 4, 8
            ),
            new THREE.MeshStandardMaterial({
                color: 0x262b53
            })
        );

        leg.position.set(side * 0.18, 0.38, 0);
        player.add(leg);
    }

    player.position.set(0, 0, 2);
    scene.add(player);

    // Keyboard movement
    const keys = {};

    window.addEventListener("keydown", e => {
        keys[e.key.toLowerCase()] = true;
    });

    window.addEventListener("keyup", e => {
        keys[e.key.toLowerCase()] = false;
    });

    // Camera follow
    const cameraOffset = new THREE.Vector3(
        0, 6, 9
    );

    const clock = new THREE.Clock();

    function animate() {

        requestAnimationFrame(animate);

        const delta = Math.min(
            clock.getDelta(), 0.05
        );

        const speed = 5 * delta;

        let moving = false;

        if (keys["w"] || keys["arrowup"]) {
            player.position.z -= speed;
            moving = true;
        }

        if (keys["s"] || keys["arrowdown"]) {
            player.position.z += speed;
            moving = true;
        }

        if (keys["a"] || keys["arrowleft"]) {
            player.position.x -= speed;
            moving = true;
        }

        if (keys["d"] || keys["arrowright"]) {
            player.position.x += speed;
            moving = true;
        }

        // Keep character on island
        const distance = Math.sqrt(
            player.position.x ** 2 +
            player.position.z ** 2
        );

        if (distance > 12) {
            player.position.x *= 12 / distance;
            player.position.z *= 12 / distance;
        }

        // Character faces movement direction
        if (moving) {
            player.rotation.y = Math.atan2(
                player.position.x -
                (player.userData.oldX || 0),
                player.position.z -
                (player.userData.oldZ || 0)
            );
        }

        player.userData.oldX = player.position.x;
        player.userData.oldZ = player.position.z;

        // Gentle character animation
        if (moving) {
            player.position.y =
                Math.abs(Math.sin(clock.elapsedTime * 9)) * 0.12;
        } else {
            player.position.y = 0;
        }

        // Camera follows player
        const desiredCamera = player.position.clone()
            .add(cameraOffset);

        camera.position.lerp(desiredCamera, 0.08);

        camera.lookAt(
            player.position.x,
            player.position.y + 0.8,
            player.position.z
        );

        // Portal animation
        portals.forEach((portal, index) => {
            portal.children[0].rotation.z += delta * 0.7;
            portal.children[0].scale.setScalar(
                1 + Math.sin(
                    clock.elapsedTime * 2 + index
                ) * 0.05
            );
        });

        renderer.render(scene, camera);
    }

    animate();

    // Responsive resizing
    window.addEventListener("resize", () => {

        camera.aspect =
            window.innerWidth / window.innerHeight;

        camera.updateProjectionMatrix();

        renderer.setSize(
            window.innerWidth,
            window.innerHeight
        );
    });

    </script>
    </body>
    </html>
    """

    components.html(
        fantasy_world,
        height=650,
        scrolling=False
    )

    st.success(
        "Welcome to your fantasy island! "
        "Explore the four magical portals."
    )


# ------------------------------
# MOOD ROOMS
# ------------------------------

rooms = {
    "Happy Replay ❤️": {
        "icon": "❤️",
        "title": "Happy Replay",
        "description": "Return to the moments that made you smile.",
        "message": "Your happy memories will live here."
    },
    "Anger Arena 🔥": {
        "icon": "🔥",
        "title": "Anger Arena",
        "description": "Express your frustration through fictional AI roleplay.",
        "message": "Enter your fictional argument arena."
    },
    "Comfort Zone 💙": {
        "icon": "💙",
        "title": "Comfort Zone",
        "description": "Relax, reflect and have a supportive conversation.",
        "message": "Take a breath. This is your peaceful space."
    },
    "Comedy Battle 😂": {
        "icon": "😂",
        "title": "Comedy Battle",
        "description": "Funny challenges, jokes and fictional roast battles.",
        "message": "Get ready for a comedy showdown!"
    }
}

if st.session_state.selected_room in rooms:

    room = rooms[st.session_state.selected_room]

    st.markdown(
        f"# {room['icon']} {room['title']}"
    )

    st.write(room["description"])

    st.info(room["message"])

    st.markdown("### Coming next")

    st.write(
        "This room will soon support your saved fictional "
        "characters, AI conversations and personal memories."
    )

    st.button(
        "← Explore more rooms",
        on_click=lambda: setattr(
            st.session_state,
            "selected_room",
            "My Fantasy World"
        )
    )


# ------------------------------
# OTHER MODULES
# ------------------------------

elif st.session_state.selected_room == "Character Studio 🎭":

    st.title("🎭 Character Studio")

    st.write(
        "Create your own fictional AI characters "
        "from an uploaded photo and personality description."
    )

    st.info(
        "The private photo-to-avatar generation feature "
        "will be added in the next development phase."
    )

elif st.session_state.selected_room == "Memory Collector 📖":

    st.title("📖 Memory Collector")

    st.write("Save moments from your day.")

    st.text_input(
        "Give your memory a title",
        placeholder="A funny moment at college..."
    )

    st.text_area(
        "Describe what happened",
        placeholder="Write your experience here..."
    )

    st.selectbox(
        "How did you feel?",
        ["Happy", "Angry", "Funny", "Irritated", "Sad", "Neutral"]
    )

    st.button("Save memory", disabled=True)

    st.caption("Memory storage will be connected in a later phase.")

elif st.session_state.selected_room == "Time Machine ⏳":

    st.title("⏳ Time Machine")

    st.write(
        "Travel back through your saved daily experiences."
    )

    st.info("Your personal memory timeline is coming soon.")

elif st.session_state.selected_room == "My Profile 👤":

    st.title("👤 My DAYVERSE Profile")

    name = st.text_input(
        "Explorer nickname",
        value=st.session_state.username
    )

    if st.button("Update nickname"):
        st.session_state.username = name
        st.success("Nickname updated!")

# ------------------------------
# FOOTER
# ------------------------------

st.divider()

st.markdown(
    "<center style='color:#9994b7'>"
    "🌌 DAYVERSE — Your real-life moments. "
    "Your imaginary world."
    "</center>",
    unsafe_allow_html=True
)
