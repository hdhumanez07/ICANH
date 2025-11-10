<?php

namespace Tests\Feature;

use Tests\TestCase;
use App\Models\MarcaVehiculo;
use Illuminate\Foundation\Testing\RefreshDatabase;

class MarcaVehiculoApiTest extends TestCase
{
  use RefreshDatabase;

  /**
   * Test: GET /api/marcas - Listar todas las marcas
   */
  public function test_puede_listar_marcas(): void
  {
    MarcaVehiculo::factory()->count(3)->create();

    $response = $this->getJson('/api/marcas');

    $response->assertStatus(200)
      ->assertJsonCount(3, 'data');
  }

  /**
   * Test: POST /api/marcas - Crear una nueva marca
   */
  public function test_puede_crear_marca(): void
  {
    $data = [
      'nombre_marca' => 'Mazda',
      'pais' => 'Japón'
    ];

    $response = $this->postJson('/api/marcas', $data);

    $response->assertStatus(201)
      ->assertJsonFragment(['nombre_marca' => 'Mazda']);

    $this->assertDatabaseHas('marca_vehiculos', [
      'nombre_marca' => 'Mazda',
      'pais' => 'Japón'
    ]);
  }

  /**
   * Test: GET /api/marcas/{id} - Obtener detalle de una marca
   */
  public function test_puede_obtener_detalle_marca(): void
  {
    $marca = MarcaVehiculo::factory()->create(['nombre_marca' => 'Nissan']);

    $response = $this->getJson("/api/marcas/{$marca->id}");

    $response->assertStatus(200)
      ->assertJsonFragment(['nombre_marca' => 'Nissan']);
  }

  /**
   * Test: PUT /api/marcas/{id} - Actualizar una marca
   */
  public function test_puede_actualizar_marca(): void
  {
    $marca = MarcaVehiculo::factory()->create(['nombre_marca' => 'Kia']);

    $response = $this->putJson("/api/marcas/{$marca->id}", [
      'nombre_marca' => 'Kia Motors'
    ]);

    $response->assertStatus(200)
      ->assertJsonFragment(['nombre_marca' => 'Kia Motors']);

    $this->assertDatabaseHas('marca_vehiculos', [
      'id' => $marca->id,
      'nombre_marca' => 'Kia Motors'
    ]);
  }

  /**
   * Test: DELETE /api/marcas/{id} - Eliminar una marca
   */
  public function test_puede_eliminar_marca(): void
  {
    $marca = MarcaVehiculo::factory()->create();

    $response = $this->deleteJson("/api/marcas/{$marca->id}");

    $response->assertStatus(204);

    $this->assertDatabaseMissing('marca_vehiculos', [
      'id' => $marca->id
    ]);
  }

  /**
   * Test: Validación - nombre_marca requerido
   */
  public function test_nombre_marca_es_requerido(): void
  {
    $response = $this->postJson('/api/marcas', []);

    $response->assertStatus(422)
      ->assertJsonValidationErrors(['nombre_marca']);
  }
}
