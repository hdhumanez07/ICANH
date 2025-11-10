<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
  /**
   * Run the migrations.
   */
  public function up(): void
  {
    Schema::create('persona_vehiculo', function (Blueprint $table) {
      $table->id();
      $table->foreignId('persona_id')->constrained('personas')->onDelete('cascade');
      $table->foreignId('vehiculo_id')->constrained('vehiculos')->onDelete('cascade');
      $table->timestamps();

      // Evitar duplicados
      $table->unique(['persona_id', 'vehiculo_id']);
    });
  }

  /**
   * Reverse the migrations.
   */
  public function down(): void
  {
    Schema::dropIfExists('persona_vehiculo');
  }
};
