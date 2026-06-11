document.addEventListener("DOMContentLoaded", function () {

    // ===== CAMERA SCAN =====
    if (document.getElementById("scanner")) {

        document.getElementById("start-camera").onclick = function () {

            Quagga.init({
                inputStream: {
                    type: "LiveStream",
                    target: document.querySelector("#scanner"),
                    constraints: {
                        facingMode: "environment"
                    }
                },
                decoder: {
                    readers: ["ean_reader"]
                }
            }, function (err) {
                if (!err) Quagga.start();
            });

            Quagga.onDetected(function (data) {
                let code = data.codeResult.code;
                document.getElementById("isbn").value = code;
                Quagga.stop();
                alert("ISBN detected: " + code);
            });
        };
    }

    // ===== IMAGE UPLOAD SCAN =====
    let upload = document.getElementById("barcode-image");
    if (upload) {
        upload.addEventListener("change", function (e) {
            let file = e.target.files[0];
            if (!file) return;

            Quagga.decodeSingle({
                src: URL.createObjectURL(file),
                numOfWorkers: 0,
                inputStream: {
                    size: 800
                },
                decoder: {
                    readers: ["ean_reader"]
                }
            }, function (result) {
                if (result && result.codeResult) {
                    document.getElementById("isbn").value = result.codeResult.code;
                    alert("ISBN detected: " + result.codeResult.code);
                } else {
                    alert("Could not detect barcode. Try a clearer image.");
                }
            });
        });
    }

});
