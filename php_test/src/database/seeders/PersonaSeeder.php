<?php

namespace Database\Seeders;

use App\Models\Persona;
use Illuminate\Database\Seeder;

class PersonaSeeder extends Seeder
{
  /**
   * Run the database seeds.
   */
  public function run(): void
  {
    $personas = [
      ['nombre' => 'Juan Pérez', 'cedula' => '1234567890'],
      ['nombre' => 'María García', 'cedula' => '0987654321'],
      ['nombre' => 'Carlos Rodríguez', 'cedula' => '1122334455'],
      ['nombre' => 'Ana Martínez', 'cedula' => '5544332211'],
      ['nombre' => 'Luis González', 'cedula' => '9988776655'],
      ['nombre' => 'Laura Sánchez', 'cedula' => '5566778899'],
      ['nombre' => 'Pedro Ramírez', 'cedula' => '3344556677'],
      ['nombre' => 'Sofia López', 'cedula' => '7766554433'],
      ['nombre' => 'Diego Torres', 'cedula' => '2233445566'],
      ['nombre' => 'Valentina Cruz', 'cedula' => '6655443322'],
    ];

    foreach ($personas as $persona) {
      Persona::create($persona);
    }
  }
}
