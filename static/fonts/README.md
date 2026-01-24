# Fonts Directory

This folder is for storing custom fonts used in the Feedback Monitor system.

## Folder Structure

```
fonts/
├── fonts.css          # CSS file with @font-face definitions
├── README.md          # This file
├── Battambang-Regular.woff2
├── Battambang-Bold.woff2
├── Inter-Regular.woff2
├── Inter-Medium.woff2
├── Inter-SemiBold.woff2
├── Inter-Bold.woff2
└── ... (other font files)
```

## Recommended Fonts

### For Khmer Text
1. **Battambang** - Beautiful traditional Khmer font
   - Download: https://fonts.google.com/specimen/Battambang
   
2. **Kantumruy Pro** - Modern Khmer font
   - Download: https://fonts.google.com/specimen/Kantumruy+Pro

3. **Noto Sans Khmer** - Clean, versatile Khmer font
   - Download: https://fonts.google.com/specimen/Noto+Sans+Khmer

### For English/Latin Text
1. **Inter** - Modern, clean sans-serif
   - Download: https://fonts.google.com/specimen/Inter

2. **Roboto** - Popular Google font
   - Download: https://fonts.google.com/specimen/Roboto

## How to Add Fonts

1. Download font files (preferably `.woff2` and `.woff` formats for web)
2. Place them in this `fonts/` directory
3. Edit `fonts.css` to add the `@font-face` definitions
4. Include the CSS in your base template:
   ```html
   <link rel="stylesheet" href="{% static 'fonts/fonts.css' %}">
   ```

## Converting Font Formats

If you have `.ttf` or `.otf` files, you can convert them to `.woff2` using:
- Online: https://cloudconvert.com/ttf-to-woff2
- Command line: `woff2_compress font.ttf`

## Usage in CSS

After setting up fonts, use them like this:

```css
body {
    font-family: 'Battambang', 'Inter', sans-serif;
}
```
