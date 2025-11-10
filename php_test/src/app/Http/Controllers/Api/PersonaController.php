<?php

namespace App\Http\Controllers\Api;

use App\Http\Controllers\Controller;
use App\Http\Requests\StorePersonaRequest;
use App\Http\Requests\UpdatePersonaRequest;
use App\Http\Resources\PersonaResource;
use App\Http\Resources\VehiculoResource;
use App\Models\Persona;
use Illuminate\Http\JsonResponse;
use Illuminate\Http\Resources\Json\AnonymousResourceCollection;

class PersonaController extends Controller
{
  /**
   * Display a listing of the resource.
   * 
   * @OA\Get(
   *     path="/api/personas",
   *     summary="Listar todas las personas",
   *     tags={"Personas"},
   *     @OA\Response(
   *         response=200,
   *         description="Lista de personas exitosa",
   *         @OA\JsonContent(
   *             type="object",
   *             @OA\Property(
   *                 property="data",
   *                 type="array",
   *                 @OA\Items(
   *                     type="object",
   *                     @OA\Property(property="id", type="integer", example=1),
   *                     @OA\Property(property="nombre", type="string", example="Juan Pérez"),
   *                     @OA\Property(property="cedula", type="string", example="1234567890"),
   *                     @OA\Property(property="vehiculos", type="array", @OA\Items())
   *                 )
   *             )
   *         )
   *     )
   * )
   */
  public function index(): AnonymousResourceCollection
  {
    $personas = Persona::with('vehiculos.marca')->get();
    return PersonaResource::collection($personas);
  }

  /**
   * Store a newly created resource in storage.
   * 
   * @OA\Post(
   *     path="/api/personas",
   *     summary="Crear una nueva persona",
   *     tags={"Personas"},
   *     @OA\RequestBody(
   *         required=true,
   *         @OA\JsonContent(
   *             required={"nombre", "cedula"},
   *             @OA\Property(property="nombre", type="string", example="María González"),
   *             @OA\Property(property="cedula", type="string", example="9876543210")
   *         )
   *     ),
   *     @OA\Response(
   *         response=201,
   *         description="Persona creada exitosamente"
   *     ),
   *     @OA\Response(
   *         response=422,
   *         description="Error de validación"
   *     )
   * )
   */
  public function store(StorePersonaRequest $request): JsonResponse
  {
    $persona = Persona::create($request->validated());

    return (new PersonaResource($persona))
      ->response()
      ->setStatusCode(201);
  }

  /**
   * Display the specified resource.
   * 
   * @OA\Get(
   *     path="/api/personas/{id}",
   *     summary="Obtener una persona específica",
   *     tags={"Personas"},
   *     @OA\Parameter(
   *         name="id",
   *         in="path",
   *         required=true,
   *         description="ID de la persona",
   *         @OA\Schema(type="integer")
   *     ),
   *     @OA\Response(
   *         response=200,
   *         description="Persona encontrada"
   *     ),
   *     @OA\Response(
   *         response=404,
   *         description="Persona no encontrada"
   *     )
   * )
   */
  public function show(Persona $persona): PersonaResource
  {
    $persona->load('vehiculos.marca');
    return new PersonaResource($persona);
  }

  /**
   * Update the specified resource in storage.
   * 
   * @OA\Put(
   *     path="/api/personas/{id}",
   *     summary="Actualizar una persona",
   *     tags={"Personas"},
   *     @OA\Parameter(
   *         name="id",
   *         in="path",
   *         required=true,
   *         description="ID de la persona",
   *         @OA\Schema(type="integer")
   *     ),
   *     @OA\RequestBody(
   *         required=true,
   *         @OA\JsonContent(
   *             @OA\Property(property="nombre", type="string", example="María González"),
   *             @OA\Property(property="cedula", type="string", example="9876543210")
   *         )
   *     ),
   *     @OA\Response(
   *         response=200,
   *         description="Persona actualizada exitosamente"
   *     ),
   *     @OA\Response(
   *         response=404,
   *         description="Persona no encontrada"
   *     ),
   *     @OA\Response(
   *         response=422,
   *         description="Error de validación"
   *     )
   * )
   */
  public function update(UpdatePersonaRequest $request, Persona $persona): PersonaResource
  {
    $persona->update($request->validated());

    return new PersonaResource($persona);
  }

  /**
   * Remove the specified resource from storage.
   * 
   * @OA\Delete(
   *     path="/api/personas/{id}",
   *     summary="Eliminar una persona",
   *     tags={"Personas"},
   *     @OA\Parameter(
   *         name="id",
   *         in="path",
   *         required=true,
   *         description="ID de la persona",
   *         @OA\Schema(type="integer")
   *     ),
   *     @OA\Response(
   *         response=204,
   *         description="Persona eliminada exitosamente"
   *     ),
   *     @OA\Response(
   *         response=404,
   *         description="Persona no encontrada"
   *     )
   * )
   */
  public function destroy(Persona $persona): JsonResponse
  {
    $persona->delete();

    return response()->json(null, 204);
  }

  /**
   * Get all vehicles owned by a person.
   * 
   * @OA\Get(
   *     path="/api/personas/{id}/vehiculos",
   *     summary="Obtener vehículos de una persona",
   *     tags={"Personas"},
   *     @OA\Parameter(
   *         name="id",
   *         in="path",
   *         required=true,
   *         description="ID de la persona",
   *         @OA\Schema(type="integer")
   *     ),
   *     @OA\Response(
   *         response=200,
   *         description="Lista de vehículos de la persona"
   *     ),
   *     @OA\Response(
   *         response=404,
   *         description="Persona no encontrada"
   *     )
   * )
   */
  public function vehiculos(Persona $persona): AnonymousResourceCollection
  {
    $persona->load('vehiculos.marca');
    return VehiculoResource::collection($persona->vehiculos);
  }
}
