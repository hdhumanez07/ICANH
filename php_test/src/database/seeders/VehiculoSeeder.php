<?php

namespace Database\Seeders;

use App\Models\Vehiculo;
use App\Models\MarcaVehiculo;
use App\Models\Persona;
use Illuminate\Database\Seeder;

class VehiculoSeeder extends Seeder
{
  /**
   * Run the database seeds.
   */
  public function run(): void
  {
    $colores = ['Rojo', 'Azul', 'Negro', 'Blanco', 'Plata', 'Gris', 'Verde', 'Amarillo'];

    $vehiculos = [
      ['modelo' => 'Corolla', 'marca' => 'Toyota', 'numero_puertas' => 4, 'color' => 'Blanco'],
      ['modelo' => 'Civic', 'marca' => 'Honda', 'numero_puertas' => 4, 'color' => 'Azul'],
      ['modelo' => 'Mustang', 'marca' => 'Ford', 'numero_puertas' => 2, 'color' => 'Rojo'],
      ['modelo' => 'Camaro', 'marca' => 'Chevrolet', 'numero_puertas' => 2, 'color' => 'Negro'],
      ['modelo' => 'Golf', 'marca' => 'Volkswagen', 'numero_puertas' => 4, 'color' => 'Gris'],
      ['modelo' => 'X5', 'marca' => 'BMW', 'numero_puertas' => 5, 'color' => 'Negro'],
      ['modelo' => 'Clase C', 'marca' => 'Mercedes-Benz', 'numero_puertas' => 4, 'color' => 'Plata'],
      ['modelo' => 'Sentra', 'marca' => 'Nissan', 'numero_puertas' => 4, 'color' => 'Blanco'],
      ['modelo' => 'Tucson', 'marca' => 'Hyundai', 'numero_puertas' => 5, 'color' => 'Verde'],
      ['modelo' => 'CX-5', 'marca' => 'Mazda', 'numero_puertas' => 5, 'color' => 'Rojo'],
      ['modelo' => 'Sandero', 'marca' => 'Renault', 'numero_puertas' => 4, 'color' => 'Azul'],
      ['modelo' => '208', 'marca' => 'Peugeot', 'numero_puertas' => 4, 'color' => 'Amarillo'],
      ['modelo' => 'RAV4', 'marca' => 'Toyota', 'numero_puertas' => 5, 'color' => 'Negro'],
      ['modelo' => 'Accord', 'marca' => 'Honda', 'numero_puertas' => 4, 'color' => 'Plata'],
      ['modelo' => 'F-150', 'marca' => 'Ford', 'numero_puertas' => 4, 'color' => 'Azul'],
    ];

    foreach ($vehiculos as $vehiculoData) {
      $marca = MarcaVehiculo::where('nombre_marca', $vehiculoData['marca'])->first();

      if ($marca) {
        $vehiculo = Vehiculo::create([
          'modelo' => $vehiculoData['modelo'],
          'marca_id' => $marca->id,
          'numero_puertas' => $vehiculoData['numero_puertas'],
          'color' => $vehiculoData['color'],
        ]);

        $personas = Persona::inRandomOrder()->limit(rand(1, 3))->get();
        $vehiculo->propietarios()->attach($personas->pluck('id'));
      }
    }
  }
}
