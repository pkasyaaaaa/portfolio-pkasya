const fs = require('fs');
const files = ['index.html', 'chatbot.html', 'krypital.html', 'aileadgen.html', 'mentalhealthunlocked.html', 'stylesatce.html', 'volunteermatch.html'];

files.forEach(file => {
    let content = fs.readFileSync(file, 'utf8');
    
    // Fix double-encoded UTF-8 characters
    content = content.replace(/Ã¢â‚¬â€ /g, '—');
    content = content.replace(/Ã¢â‚¬â€/g, '—');
    content = content.replace(/Ã¢â‚¬â€œ/g, '—');
    content = content.replace(/Ã¢â‚¬Â /g, '"');
    content = content.replace(/Ã¢â€ Â\s/g, '← ');
    content = content.replace(/Ã¢â€ Â/g, '←');
    content = content.replace(/â€”/g, '—');
    content = content.replace(/â†—/g, '↗');
    content = content.replace(/â†\s/g, '← ');
    content = content.replace(/â† /g, '←');
    content = content.replace(/Â©/g, '©');
    content = content.replace(/Â·/g, '·');
    content = content.replace(/âœ¦/g, '✦');
    content = content.replace(/Ã¢â€ Â /g, '← ');

    fs.writeFileSync(file, content, 'utf8');
});
console.log('Fixed all encodings!');
