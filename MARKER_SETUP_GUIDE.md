# 🎯 AR Marker Setup Guide

## 📸 Generated Marker Images

Three marker images have been created for your Magic Portal Adventure:

1. **circle_marker.png** - Portal 1 (Welcome Portal)
2. **triangle_marker.png** - Portal 2 (Mystic Gateway)
3. **square_marker.png** - Portal 3 (Treasure Portal)

## 🔧 Creating NFT Marker Descriptors

### Step 1: Access NFT Marker Creator
Go to: https://carnaux.github.io/NFT-Marker-Creator/#/

### Step 2: Upload Each Marker
For each image (circle, triangle, square):

1. Click "Upload Image"
2. Select the marker image file
3. Wait for processing (may take 1-2 minutes)
4. Download the generated files:
   - `marker_name.fset`
   - `marker_name.fset3`
   - `marker_name.iset`

### Step 3: Rename Files
Rename the downloaded files to match our AR experience:

- Circle marker files → `circle.fset`, `circle.fset3`, `circle.iset`
- Triangle marker files → `triangle.fset`, `triangle.fset3`, `triangle.iset`
- Square marker files → `square.fset`, `square.fset3`, `square.iset`

### Step 4: Replace Files
Replace the existing marker files in your project directory:
- Remove old files: `ap.*`, `alp.*`, `priza.*`
- Add new files: `circle.*`, `triangle.*`, `square.*`

## 🖨️ Printing Markers

### Recommended Settings:
- **Paper**: White, matte finish
- **Size**: At least 10cm x 10cm (4" x 4") each
- **Quality**: High resolution (300 DPI minimum)
- **Colors**: Black and white (no grayscale)

### Tips:
- Print larger markers for better detection (15cm x 15cm recommended)
- Ensure good lighting when using markers
- Keep markers flat and unobstructed
- Avoid glossy paper (causes reflections)

## 📱 Testing Your Markers

1. Print all three markers
2. Open your deployed AR experience
3. Point camera at circle marker first
4. Follow the guided experience through all three portals

## 🔍 Troubleshooting

### If markers don't detect:
- Check lighting (avoid shadows and reflections)
- Ensure markers are flat and clearly visible
- Try different distances (30cm - 1m from camera)
- Clean camera lens

### If sequence doesn't work:
- Make sure to discover markers in order: circle → triangle → square
- Wait for UI instructions to update between markers
- Check browser console for error messages

## ⚡ Quick Start (After NFT Generation)

1. Generate NFT files using the online tool
2. Replace marker files in your project
3. Update `index.html` marker URLs (circle, triangle, square)
4. Deploy and test!

Your AR experience is ready to provide the ultimate Grade 10 demonstration! 🏆