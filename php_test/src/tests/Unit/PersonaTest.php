<?php

namespace Tests\Unit;

use Tests\TestCase;
use App\Models\Persona;
use Illuminate\Foundation\Testing\RefreshDatabase;

class PersonaTest extends TestCase
{
  use RefreshDatabase;

  /**
   * Test: Crear una persona
   */
  public function test_puede_crear_persona(): void
  {
    $persona = Persona::create([
      'nombre' => 'Juan Pérez',
      'cedula' => '123456789'
    ]);

    $this->assertDatabaseHas('personas', [
      'cedula' => '123456789',
      'nombre' => 'Juan Pérez'
    ]);
  }

  /**
   * Test: La cédula debe ser única
   */
  public function test_cedula_debe_ser_unica(): void
  {
    Persona::create([
      'nombre' => 'María García',
      'cedula' => '111222333'
    ]);

    $this->expectException(\Illuminate\Database\QueryException::class);

    Persona::create([
      'nombre' => 'Pedro López',
      'cedula' => '111222333'
    ]);
  }

  public function test_persona_puede_tener_vehiculos(): void
  {
    $persona = Persona::factory()->create();

    $this->assertInstanceOf(
      \Illuminate\Database\Eloquent\Collection::class,
      $persona->vehiculos
    );
  }

  /**
   * Test: Obtener nombre completo
   */
  public function test_obtiene_nombre_completo(): void
  {
    $persona = Persona::factory()->create([
      'nombre' => 'Carlos Rodríguez'
    ]);

    $this->assertEquals('Carlos Rodríguez', $persona->nombre);
  }
}
