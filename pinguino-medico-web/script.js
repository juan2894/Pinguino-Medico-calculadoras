// --- Lógica para la Calculadora de IMC (Versión con Backend) ---

const pesoInput = document.getElementById('peso');
const alturaInput = document.getElementById('altura');
const calculateImcBtn = document.getElementById('calculate-imc-btn');
const imcResultArea = document.getElementById('imc-result');

// La función que se ejecuta al hacer clic ahora es "async"
// porque tiene que esperar una respuesta de la red.
calculateImcBtn.addEventListener('click', async function() {

    const peso = parseFloat(pesoInput.value);
    const alturaCm = parseFloat(alturaInput.value);

    if (isNaN(peso) || isNaN(alturaCm) || peso <= 0 || alturaCm <= 0) {
        imcResultArea.innerHTML = "<p>Por favor, ingrese valores válidos para peso y altura.</p>";
        return;
    }

    // 1. Preparamos los datos para enviarlos al servidor en formato JSON.
    const dataToSend = {
        peso: peso,
        altura: alturaCm
    };

    try {
        // 2. Usamos la API "fetch" para enviar los datos al endpoint de nuestro servidor Python.
        const response = await fetch('http://127.0.0.1:5000/api/imc', {
            method: 'POST', // El método debe coincidir con el definido en Flask
            headers: {
                'Content-Type': 'application/json' // Le decimos al servidor que estamos enviando JSON
            },
            body: JSON.stringify(dataToSend) // Convertimos nuestro objeto de datos a un string JSON
        });

        // 3. Convertimos la respuesta del servidor de vuelta a un objeto JavaScript.
        const result = await response.json();

        // 4. Verificamos si el servidor nos devolvió un error.
        if (response.ok) {
            // Si todo salió bien (código 200), mostramos los resultados.
            imcResultArea.innerHTML = `
                <p><strong>IMC:</strong> ${result.imc}</p>
                <p><strong>Clasificación:</strong> ${result.clasificacion}</p>
            `;
        } else {
            // Si el servidor devolvió un error (código 400), mostramos el mensaje de error.
            imcResultArea.innerHTML = `<p>Error: ${result.error}</p>`;
        }

    } catch (error) {
        // Esto captura errores de red (ej: si el servidor Python no está corriendo).
        console.error('Error al conectar con el servidor:', error);
        imcResultArea.innerHTML = "<p>No se pudo conectar con el servidor. ¿Está en ejecución?</p>";
    }
});
