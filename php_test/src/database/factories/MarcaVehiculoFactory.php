<?php

namespace Database\Factories;

use App\Models\MarcaVehiculo;
use Illuminate\Database\Eloquent\Factories\Factory;

class MarcaVehiculoFactory extends Factory
{
  protected $model = MarcaVehiculo::class;

  public function definition(): array
  {
    return [
      'nombre_marca' => fake()->randomElement(['Toyota', 'Honda', 'Ford', 'Chevrolet', 'Nissan', 'Mazda', 'BMW', 'Mercedes-Benz']),
      'pais' => fake()->randomElement(['Japón', 'Estados Unidos', 'Alemania', 'Corea del Sur', 'Francia', 'Italia']),
    ];
  }
}
