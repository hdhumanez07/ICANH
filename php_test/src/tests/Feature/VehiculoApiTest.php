<?php

namespace Tests\Feature;

use Tests\TestCase;
use App\Models\MarcaVehiculo;
use App\Models\Persona;
use App\Models\Vehiculo;
use Illuminate\Foundation\Testing\RefreshDatabase;

class VehiculoApiTest extends TestCase
{
  use RefreshDatabase;

  protected $marca;

  protected function setUp(): void
  {
    parent::setUp();
    $this->marca = MarcaVehiculo::factory()->create();
  }

  /**
   * Test: GET /api/vehiculos - Listar todos los vehículos
   */
  public function test_puede_listar_vehiculos(): void
  {
    Vehiculo::factory()->count(3)->create(['marca_id' => $this->marca->id]);

    $response = $this->getJson('/api/vehiculos');

    $response->assertStatus(200)
      ->assertJsonCount(3, 'data');
  }

  /**
   * Test: POST /api/vehiculos - Crear un nuevo vehículo
   */
  public function test_puede_crear_vehiculo(): void
  {
    $data = [
      'modelo' => 'Civic',
      'marca_id' => $this->marca->id,
      'numero_puertas' => 4,
      'color' => 'Azul'
    ];

    $response = $this->postJson('/api/vehiculos', $data);

    $response->assertStatus(201)
      ->assertJsonFragment(['modelo' => 'Civic']);

    $this->assertDatabaseHas('vehiculos', [
      'modelo' => 'Civic',
      'color' => 'Azul'
    ]);
  }

  /**
   * Test: POST /api/vehiculos/{id}/propietarios - Agregar propietario
   */
  public function test_puede_agregar_propietario_a_vehiculo(): void
  {
    $vehiculo = Vehiculo::factory()->create(['marca_id' => $this->marca->id]);
    $persona = Persona::factory()->create();

    $response = $this->postJson("/api/vehiculos/{$vehiculo->id}/propietarios", [
      'persona_id' => $persona->id
    ]);

    $response->assertStatus(200)
      ->assertJsonFragment(['message' => 'Propietario agregado exitosamente']);

    $this->assertDatabaseHas('persona_vehiculo', [
      'vehiculo_id' => $vehiculo->id,
      'persona_id' => $persona->id
    ]);
  }

  /**
   * Test: DELETE /api/vehiculos/{id}/propietarios/{persona_id} - Eliminar propietario
   */
  public function test_puede_eliminar_propietario_de_vehiculo(): void
  {
    $vehiculo = Vehiculo::factory()->create(['marca_id' => $this->marca->id]);
    $persona = Persona::factory()->create();

    $vehiculo->propietarios()->attach($persona->id);

    $response = $this->deleteJson("/api/vehiculos/{$vehiculo->id}/propietarios/{$persona->id}");

    $response->assertStatus(200)
      ->assertJsonFragment(['message' => 'Propietario eliminado exitosamente']);

    $this->assertDatabaseMissing('persona_vehiculo', [
      'vehiculo_id' => $vehiculo->id,
      'persona_id' => $persona->id
    ]);
  }

  public function test_no_puede_agregar_propietario_duplicado(): void
  {
    $vehiculo = Vehiculo::factory()->create(['marca_id' => $this->marca->id]);
    $persona = Persona::factory()->create();

    $vehiculo->propietarios()->attach($persona->id);

    $response = $this->postJson("/api/vehiculos/{$vehiculo->id}/propietarios", [
      'persona_id' => $persona->id
    ]);

    $response->assertStatus(400)
      ->assertJsonFragment(['message' => 'Esta persona ya es propietaria de este vehículo']);
  }

  /**
   * Test: Validación de campos requeridos
   */
  public function test_validacion_campos_requeridos_vehiculo(): void
  {
    $response = $this->postJson('/api/vehiculos', []);

    $response->assertStatus(422)
      ->assertJsonValidationErrors(['modelo', 'marca_id', 'numero_puertas', 'color']);
  }

  /**
   * Test: Un vehículo puede tener múltiples propietarios
   */
  public function test_vehiculo_puede_tener_multiples_propietarios(): void
  {
    $vehiculo = Vehiculo::factory()->create(['marca_id' => $this->marca->id]);
    $persona1 = Persona::factory()->create();
    $persona2 = Persona::factory()->create();

    $vehiculo->propietarios()->attach([$persona1->id, $persona2->id]);

    $this->assertEquals(2, $vehiculo->propietarios()->count());
  }
}
