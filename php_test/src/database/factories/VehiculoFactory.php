<?php

namespace Database\Factories;

use App\Models\Vehiculo;
use App\Models\MarcaVehiculo;
use Illuminate\Database\Eloquent\Factories\Factory;

class VehiculoFactory extends Factory
{
  protected $model = Vehiculo::class;

  public function definition(): array
  {
    return [
      'marca_id' => MarcaVehiculo::factory(),
      'modelo' => fake()->randomElement(['Corolla', 'Civic', 'Focus', 'Accent', 'Sentra']) . ' ' . fake()->year(),
      'color' => fake()->randomElement(['Blanco', 'Negro', 'Gris', 'Rojo', 'Azul', 'Plateado']),
      'numero_puertas' => fake()->randomElement([2, 4, 5]),
    ];
  }
}
