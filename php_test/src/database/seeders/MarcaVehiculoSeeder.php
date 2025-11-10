<?php

namespace Database\Seeders;

use App\Models\MarcaVehiculo;
use Illuminate\Database\Seeder;

class MarcaVehiculoSeeder extends Seeder
{
  /**
   * Run the database seeds.
   */
  public function run(): void
  {
    $marcas = [
      ['nombre_marca' => 'Toyota', 'pais' => 'Japón'],
      ['nombre_marca' => 'Honda', 'pais' => 'Japón'],
      ['nombre_marca' => 'Ford', 'pais' => 'Estados Unidos'],
      ['nombre_marca' => 'Chevrolet', 'pais' => 'Estados Unidos'],
      ['nombre_marca' => 'Volkswagen', 'pais' => 'Alemania'],
      ['nombre_marca' => 'BMW', 'pais' => 'Alemania'],
      ['nombre_marca' => 'Mercedes-Benz', 'pais' => 'Alemania'],
      ['nombre_marca' => 'Nissan', 'pais' => 'Japón'],
      ['nombre_marca' => 'Hyundai', 'pais' => 'Corea del Sur'],
      ['nombre_marca' => 'Mazda', 'pais' => 'Japón'],
      ['nombre_marca' => 'Renault', 'pais' => 'Francia'],
      ['nombre_marca' => 'Peugeot', 'pais' => 'Francia'],
    ];

    foreach ($marcas as $marca) {
      MarcaVehiculo::create($marca);
    }
  }
}
