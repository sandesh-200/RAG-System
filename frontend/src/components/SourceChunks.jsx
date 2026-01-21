// export default function SourceChunks({ chunks }) {
//   return (
//     <div>
//       <h4>Sources</h4>
//       {chunks.map((chunk, index) => (
//         <div
//           key={index}
//           style={{
//             background: "#f5f5f5",
//             padding: "8px",
//             marginBottom: "8px",
//             borderRadius: "4px"
//           }}
//         >
//           <strong>Chunk {index + 1}</strong>
//           <p>{chunk.text}</p>
//         </div>
//       ))}
//     </div>
//   );
// }


export default function SourceChunks({ chunks }) {
  return (
    <div className="mt-2">
      <h4 className="text-sm font-semibold text-gray-700 mb-2">
        Sources
      </h4>

      <div className="space-y-2 max-h-48 overflow-y-auto">
        {chunks.map((chunk, index) => (
          <div
            key={index}
            className="bg-gray-50 border rounded p-3 text-xs text-gray-700"
          >
            <div className="font-medium mb-1">
              Chunk {index + 1}
            </div>
            <p>{chunk.text}</p>
          </div>
        ))}
      </div>
    </div>
  );
}
