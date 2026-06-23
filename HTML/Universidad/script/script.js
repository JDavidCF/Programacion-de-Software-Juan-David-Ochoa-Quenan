function calcular() {
  let semestres = document.getElementById("semestres").value;

  let costo = 3500000; // base ejemplo
  let total = semestres * costo;

  document.getElementById("resultado").innerText =
    "Costo total: $" + total;
}