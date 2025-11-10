<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Factories\HasFactory;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\BelongsTo;
use Illuminate\Database\Eloquent\Relations\BelongsToMany;

/**
 * Modelo Vehiculo
 * 
 * Representa un vehículo con sus características y relaciones.
 * 
 * @package App\Models
 * @author ICANH
 * @version 1.0.0
 * 
 * @property int $id ID único del vehículo
 * @property string $modelo Modelo del vehículo
 * @property int $marca_id ID de la marca del vehículo (FK)
 * @property int $numero_puertas Número de puertas del vehículo
 * @property string $color Color del vehículo
 * @property \Illuminate\Support\Carbon $created_at Fecha de creación
 * @property \Illuminate\Support\Carbon $updated_at Fecha de última actualización
 * 
 * @property-read \App\Models\MarcaVehiculo $marca
 * @property-read \Illuminate\Database\Eloquent\Collection|\App\Models\Persona[] $propietarios
 */
class Vehiculo extends Model
{
  use HasFactory;

  /**
   * Los atributos que son asignables en masa.
   *
   * @var array<int, string>
   */
  protected $fillable = [
    'modelo',
    'marca_id',
    'numero_puertas',
    'color',
  ];

  /**
   * Los atributos que deben ser convertidos.
   *
   * @var array<string, string>
   */
  protected $casts = [
    'numero_puertas' => 'integer',
  ];

  /**
   * Relación muchos a uno con MarcaVehiculo
   * 
   * Obtiene la marca a la que pertenece este vehículo.
   *
   * @return \Illuminate\Database\Eloquent\Relations\BelongsTo
   */
  public function marca(): BelongsTo
  {
    return $this->belongsTo(MarcaVehiculo::class, 'marca_id');
  }

  /**
   * Relación muchos a muchos con Persona
   * 
   * Obtiene todos los propietarios de este vehículo.
   * Utiliza la tabla pivote 'persona_vehiculo' con timestamps.
   *
   * @return \Illuminate\Database\Eloquent\Relations\BelongsToMany
   */
  public function propietarios(): BelongsToMany
  {
    return $this->belongsToMany(Persona::class, 'persona_vehiculo')
      ->withTimestamps();
  }
}
