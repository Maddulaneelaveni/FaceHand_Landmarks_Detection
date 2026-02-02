import mediapipe as mp

print("MediaPipe version:", mp.__version__)
print("MediaPipe module path:", mp.__file__)
print("Has mp.solutions:", hasattr(mp, "solutions"))

if hasattr(mp, "solutions"):
    print("MediaPipe setup is correct ✅")
else:
    print("MediaPipe setup is broken ❌")
