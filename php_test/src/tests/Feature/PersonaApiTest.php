<?php

namespace Tests\Feature;

use Tests\TestCase;
use App\Models\Persona;
use Illuminate\Foundation\Testing\RefreshDatabase;

class PersonaApiTest extends TestCase
{
  use RefreshDatabase;

  /**
   * Test: GET /api/personas - Listar todas las personas
   */
  public function test_puede_listar_personas(): void
  {
    Persona::factory()->count(5)->create();

    $response = $this->getJson('/api/personas');

    $response->assertStatus(200)
      ->assertJsonCount(5, 'data');
  }

  /**
   * Test: POST /api/personas - Crear una nueva persona
   */
  public function test_puede_crear_persona(): void
  {
    $data = [
      'nombre' => 'Ana Martínez',
      'cedula' => '555666777'
    ];

    $response = $this->postJson('/api/personas', $data);

    $response->assertStatus(201)
      ->assertJsonFragment(['cedula' => '555666777']);

    $this->assertDatabaseHas('personas', $data);
  }

  /**
   * Test: GET /api/personas/{id} - Obtener detalle de una persona
   */
  public function test_puede_obtener_detalle_persona(): void
  {
    $persona = Persona::factory()->create();

    $response = $this->getJson("/api/personas/{$persona->id}");

    $response->assertStatus(200)
      ->assertJsonFragment(['cedula' => $persona->cedula]);
  }

  /**
   * Test: PUT /api/personas/{id} - Actualizar una persona
   */
  public function test_puede_actualizar_persona(): void
  {
    $persona = Persona::factory()->create();

    $data = [
      'nombre' => 'Nuevo Nombre',
      'apellido' => 'Nuevo Apellido',
      'cedula' => $persona->cedula,
      'telefono' => '3009999999'
    ];

    $response = $this->putJson("/api/personas/{$persona->id}", $data);

    $response->assertStatus(200);

    $this->assertDatabaseHas('personas', [
      'id' => $persona->id,
      'nombre' => 'Nuevo Nombre'
    ]);
  }

  /**
   * Test: DELETE /api/personas/{id} - Eliminar una persona
   */
  public function test_puede_eliminar_persona(): void
  {
    $persona = Persona::factory()->create();

    $response = $this->deleteJson("/api/personas/{$persona->id}");

    $response->assertStatus(204);

    $this->assertDatabaseMissing('personas', [
      'id' => $persona->id
    ]);
  }

  /**
   * Test: Validación de campos requeridos
   */
  public function test_validacion_campos_requeridos(): void
  {
    $response = $this->postJson('/api/personas', []);

    $response->assertStatus(422)
      ->assertJsonValidationErrors(['nombre', 'cedula']);
  }

  public function test_cedula_debe_ser_unica(): void
  {
    $persona = Persona::factory()->create(['cedula' => '123456789']);

    $data = [
      'nombre' => 'Otro',
      'apellido' => 'Usuario',
      'cedula' => '123456789',
      'telefono' => '3001111111'
    ];

    $response = $this->postJson('/api/personas', $data);

    $response->assertStatus(422)
      ->assertJsonValidationErrors(['cedula']);
  }
}
