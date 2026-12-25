import cv2

def isolate_qr_code(image_path, output_path):
    image = cv2.imread(image_path)
    if image is None:
        print("Error: Could not load image.")
        return

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # This cropper looks for a light patch on a dark background. It doesn't decode QR data.
    _, thresh = cv2.threshold(gray, 120, 255, cv2.THRESH_BINARY)

    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    if not contours:
        print("No contours found.")
        return

    # A bigger bright object will win here, even if it isn't the QR code.
    largest_contour = max(contours, key=cv2.contourArea)

    x, y, w, h = cv2.boundingRect(largest_contour)

    cropped_qr = image[y:y+h, x:x+w]

    cv2.imwrite(output_path, cropped_qr)
    print(f"Success! QR code isolated and saved to {output_path}")

isolate_qr_code('unnamed.png', 'isolated_qr.png')