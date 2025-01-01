import os
import pathlib
import shutil

root = pathlib.Path(r'c:\Users\Windows-HP\OneDrive\Desktop\project\java-spring-skills-tracker')
old_pkg = 'com.example.tracker'
new_pkg = 'com.manishparamesh.gcpcloud'

for path in list(root.rglob('*.java')):
    text = path.read_text(encoding='utf-8')
    updated = text.replace(old_pkg, new_pkg)
    if updated != text:
        path.write_text(updated, encoding='utf-8')

old_main = root / 'src/main/java/com/example/tracker'
new_main = root / 'src/main/java/com/manishparamesh/gcpcloud'
if old_main.exists() and not new_main.exists():
    os.makedirs(new_main.parent, exist_ok=True)
    shutil.move(str(old_main), str(new_main))

old_test = root / 'src/test/java/com/example/tracker'
new_test = root / 'src/test/java/com/manishparamesh/gcpcloud'
if old_test.exists() and not new_test.exists():
    os.makedirs(new_test.parent, exist_ok=True)
    shutil.move(str(old_test), str(new_test))

print('Rebrand completed')
