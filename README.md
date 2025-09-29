# 🌟 The Magic Portal Adventure - AR Experience

An immersive AR (Augmented Reality) web application that creates an interactive storytelling experience using NFT markers and 3D objects. This project demonstrates advanced AR.js capabilities with sequential marker detection, user interactions, and narrative elements.

## 🎯 Project Features

### 📊 Grade Requirements Implementation:

- **Grade 5** ✅ - Shows only one object when scanning the scene
- **Grade 7** ✅ - Sequential object switching (second object appears only after first is scanned)
- **Grade 9** ✅ - Multiple interactive scenarios with user interactions
- **Grade 10** ✅ - Rich artistic and narrative value with "The Magic Portal Adventure" storyline

## 🎮 Experience Overview

**The Magic Portal Adventure** takes users on a mystical journey through three magical portals:

1. **🔵 Welcome Portal (circle marker)** - The beginning of your journey
   - Rotating 3D portal with floating particle effects
   - Welcome message and instructions
   - Unlocks the second portal after discovery

2. **🔺 Mystic Gateway (triangle marker)** - The middle passage
   - Complex 3D scene with animated energy rings
   - Only appears after the first portal is discovered
   - Unlocks the final portal after interaction

3. **🔷 Treasure Portal (square marker)** - The final destination
   - Golden victory portal with celebration animations
   - Multiple interactive elements
   - Victory messages and completion rewards

## 🔧 Technical Implementation

### Core Technologies:
- **A-Frame** - 3D/VR framework for web
- **AR.js** - Web-based AR library with NFT tracking
- **JavaScript** - Interactive logic and state management
- **GLTF/GLB** - 3D model formats

### Key Features:
- **Sequential Marker Detection** - Enforced progression through the experience
- **State Management** - Tracks user progress and discovered markers
- **Interactive Elements** - Touch/click interactions with 3D objects
- **Visual Feedback** - Animations, particle effects, and UI updates
- **Responsive Design** - Works on mobile devices and desktop

## 🎨 Artistic Elements

### Visual Design:
- Carefully crafted color schemes for each portal
- Smooth animations and particle effects
- Dynamic lighting and material properties
- Responsive UI with clear progression indicators

### Narrative Structure:
- **Beginning**: Welcome to the magical world
- **Middle**: Proving worthiness through discovery
- **End**: Achieving the treasure and completing the quest

## 📁 File Structure

```
ar-magic-portal-adventure/
├── index.html                    # Main AR application
├── README.md                    # Project documentation
├── MARKER_SETUP_GUIDE.md       # Detailed marker setup instructions
├── circle_marker.png           # Circle marker image for printing
├── triangle_marker.png         # Triangle marker image for printing
├── square_marker.png           # Square marker image for printing
├── circle.*, triangle.*, square.* # NFT marker descriptors
├── BoxInstanced.gltf           # 3D model for portals
├── scene.gltf                  # Complex 3D scene model
├── scene.bin                   # 3D scene data
├── create_markers.py           # Script to generate marker images
├── setup_markers.py            # Script to setup marker files
├── render.yaml                 # Render.com deployment config
└── textures/                   # Texture assets
    └── Atlas_baseColor.png
```

## 🚀 Getting Started

### Prerequisites:
- Modern web browser with camera access
- HTTPS connection (required for camera access)
- Printed NFT markers or display them on screen

### Running the Application:
1. Generate NFT marker files using the online tool (see MARKER_SETUP_GUIDE.md)
2. Host the files on a web server (required for HTTPS)
3. Print the three marker images (circle, triangle, square)
4. Access the application through your browser
5. Allow camera permissions
6. Point your camera at the CIRCLE marker first to begin the adventure

### NFT Markers:
The application uses three custom-generated geometric NFT markers:
- 🔵 `circle` - First portal marker (Welcome Portal)
- 🔺 `triangle` - Second portal marker (Mystic Gateway)
- 🔷 `square` - Third portal marker (Treasure Portal)

**Marker Images Included:**
- `circle_marker.png` - High-contrast circle design
- `triangle_marker.png` - High-contrast triangle design
- `square_marker.png` - High-contrast square design

**📋 Setup Instructions:**
1. Use the NFT Marker Creator at https://carnaux.github.io/NFT-Marker-Creator/#/
2. Upload each marker image to generate `.fset`, `.fset3`, and `.iset` files
3. Replace placeholder marker files with generated ones
4. Print markers and test the experience

See `MARKER_SETUP_GUIDE.md` for detailed step-by-step instructions.

## 🌐 Deployment

### Hosting Options:
1. **Render.com** (recommended for this project)
   - Free static site hosting
   - Automatic HTTPS
   - Easy GitHub integration

2. **GitHub Pages**
   - Free hosting for public repositories
   - Built-in HTTPS support

3. **Netlify**
   - Drag-and-drop deployment
   - Instant HTTPS

### Deployment Steps:
1. Push code to GitHub repository
2. Connect repository to hosting service
3. Configure build settings (static site)
4. Deploy and test with HTTPS URL

## 📱 Usage Instructions

1. **Start**: Open the AR application on your mobile device
2. **Grant Permissions**: Allow camera access when prompted
3. **First Portal**: Point camera at the first NFT marker
4. **Follow Instructions**: UI will guide you through each step
5. **Interact**: Touch/tap on 3D objects for special effects
6. **Complete**: Discover all three portals to finish the adventure

## 🎯 Interactive Features

- **Touch Interactions**: Tap on portals for special effects and messages
- **Progressive Unlocking**: Each portal unlocks the next in sequence
- **Visual Feedback**: Screen effects and animations respond to interactions
- **Dynamic UI**: Real-time instructions and progress updates

## 🏆 Achievement System

The experience includes multiple achievement levels:
- 🥉 **Portal Discoverer**: Find your first portal
- 🥈 **Gateway Walker**: Successfully progress through two portals
- 🥇 **Treasure Hunter**: Complete the entire adventure
- 💎 **Master Adventurer**: Interact with all portal elements

## 🔮 Future Enhancements

Potential improvements for higher grades:
- Add sound effects and background music
- Implement more complex 3D animations
- Add particle systems for enhanced visual effects
- Create multiple story branches
- Include voice narration
- Add multiplayer functionality

## 📝 Development Notes

### Marker Detection:
- Uses NFT (Natural Feature Tracking) for robust marker recognition
- Optimized smoothing parameters for stable tracking
- Sequential enabling prevents cheating the progression

### Performance Optimization:
- Efficient 3D model loading
- Optimized animation loops
- Minimal DOM manipulation
- Responsive design patterns

## 🤝 Contributing

This is an educational project for AR/VR coursework. Feel free to fork and enhance the experience while maintaining the core educational objectives.

## 📄 License

Educational use only. Created for AR/VR laboratory coursework.

---

**🎮 Ready to start your magical adventure? Point your camera at the first marker and let the journey begin!**