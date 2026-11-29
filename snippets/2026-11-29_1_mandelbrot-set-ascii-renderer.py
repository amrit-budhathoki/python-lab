# Title: Mandelbrot Set ASCII Renderer
# Renders the iconic Mandelbrot fractal in ASCII by computing the escape time
# for each character position. Zooms into an interesting region to show fractal detail.

def mandelbrot(c, max_iter):
    z = 0
    for n in range(max_iter):
        if abs(z) > 2:
            return n
        z = z*z + c
    return max_iter

def render_mandelbrot(xmin, xmax, ymin, ymax, width, height, max_iter):
    chars = " .:-=+*#%@"
    output = []
    for y in range(height):
        row = []
        for x in range(width):
            real = xmin + (x / width) * (xmax - xmin)
            imag = ymin + (y / height) * (ymax - ymin)
            c = complex(real, imag)
            iterations = mandelbrot(c, max_iter)
            char_index = min(int(iterations / max_iter * (len(chars) - 1)), len(chars) - 1)
            row.append(chars[char_index])
        output.append(''.join(row))
    return '\n'.join(output)

print("Mandelbrot Set - Full View:")
print(render_mandelbrot(-2.5, 1.0, -1.25, 1.25, 80, 40, 100))

print("\n" * 2)
print("Mandelbrot Set - Zoomed into Seahorse Valley:")
print(render_mandelbrot(-0.75, -0.735, 0.095, 0.11, 80, 40, 256))

print("\n" * 2)
print("Mandelbrot Set - Deep Zoom near Spiral:")
print(render_mandelbrot(-0.7485, -0.7465, 0.1091, 0.1111, 80, 40, 512))
