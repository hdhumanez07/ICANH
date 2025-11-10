<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Factories\HasFactory;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\BelongsToMany;

/**
 * Modelo Persona
 * 
 * Representa una persona que puede ser propietaria de vehículos.
 * 
 * @package App\Models
 * @author ICANH
 * @version 1.0.0
 * 
 * @property int $id ID único de la persona
 * @property string $nombre Nombre completo de la persona
 * @property string $cedula Cédula de identificación (única)
 * @property \Illuminate\Support\Carbon $created_at Fecha de creación
 * @property \Illuminate\Support\Carbon $updated_at Fecha de última actualización
 * 
 * @property-read \Illuminate\Database\Eloquent\Collection|\App\Models\Vehiculo[] $vehiculos
 */
class Persona extends Model
{
  use HasFactory;

  /**
   * Los atributos que son asignables en masa.
   *
   * @var array<int, string>
   */
  protected $fillable = [
    'nombre',
    'cedula',
  ];

  /**
   * Relación muchos a muchos con Vehiculo
   * 
   * Obtiene todos los vehículos de los que esta persona es propietaria.
   * Utiliza la tabla pivote 'persona_vehiculo' con timestamps.
   *
   * @return \Illuminate\Database\Eloquent\Relations\BelongsToMany
   */
  public function vehiculos(): BelongsToMany
  {
    return $this->belongsToMany(Vehiculo::class, 'persona_vehiculo')
      ->withTimestamps();
  }
}
