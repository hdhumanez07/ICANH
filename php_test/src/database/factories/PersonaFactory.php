<?php

namespace Database\Factories;

use App\Models\Persona;
use Illuminate\Database\Eloquent\Factories\Factory;

class PersonaFactory extends Factory
{
  protected $model = Persona::class;

  public function definition(): array
  {
    return [
      'nombre' => fake()->name(),
      'cedula' => fake()->unique()->numerify('##########'),
    ];
  }
}
